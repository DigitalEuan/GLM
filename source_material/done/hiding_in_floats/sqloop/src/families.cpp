// families.cpp : parametric rectangle gadgets, "tilted rows in a frame".
//
// k rows of w+1 squares, all tilted by the same angle theta, span the width
// W = w + f exactly:   (w+1) cos(theta) + sin(theta) = w + f.
// Rows stack vertically with pitch 1/cos(theta).  Optionally one shorter row
// is added below and above.  The triangles left over take axis squares in unit
// columns; each column sits at offset 0 or f from the integer grid (offsets
// nondecreasing left to right).
//
//   families LIBRARY.txt OUT.jsonl [partial]
//
// Writes every (w, h, d) for which the family beats the library's bloat.
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <thread>
#include <vector>

static const int MW = 31, MD = 96;

struct Shape {                       // one configuration
  int k = 0, p = 0, ba = 0, bb = 0, ta = 0, tb = 0;
  double y0 = 0, th = 0;
  int count = -1;
};

struct Row { double s, c, t, W; int L; };

// lowest y of the part of tilted square j (row 0 based at y = 0) inside the column [x, x+1]
static void extent(const Row& R, int j, double x, double& lo, double& hi) {
  // corners: BL, BR, TR, TL
  const double bx = R.s + j * R.c, by = j * R.s;
  const double px[4] = {bx, bx + R.c, bx + R.c - R.s, bx - R.s};
  const double py[4] = {by, by + R.s, by + R.s + R.c, by + R.c};
  lo = 1e9; hi = -1e9;
  const double a = x + 1e-12, b = x + 1 - 1e-12;
  for (int e = 0; e < 4; ++e) {
    const double x1 = px[e], y1 = py[e], x2 = px[(e + 1) & 3], y2 = py[(e + 1) & 3];
    double t0 = 0, t1 = 1, dx = x2 - x1;
    if (std::fabs(dx) < 1e-15) {
      if (x1 < a || x1 > b) continue;
    } else {
      double u = (a - x1) / dx, v = (b - x1) / dx;
      if (u > v) std::swap(u, v);
      t0 = std::max(t0, u); t1 = std::min(t1, v);
      if (t0 > t1) continue;
    }
    for (double t : {t0, t1}) {
      const double y = y1 + t * (y2 - y1);
      lo = std::min(lo, y); hi = std::max(hi, y);
    }
  }
}

static void best_for(int w, int h, double f, bool partial, Shape& best) {
  Row R;
  R.W = w + f; R.L = w + 1;
  const double H = h + f, rad = std::hypot((double)R.L, 1.0);
  if (R.W > rad) return;
  const double th = std::atan(1.0 / R.L) + std::acos(R.W / rad);
  R.s = std::sin(th); R.c = std::cos(th); R.t = R.s / R.c;
  const double pitch = 1.0 / R.c;
  // per column and offset: envelope of one row, and of each single square
  static thread_local std::vector<double> lo1, hi1, slo, shi;
  lo1.assign(2 * w, 0); hi1.assign(2 * w, 0);
  slo.assign(2 * w * R.L, 1e9); shi.assign(2 * w * R.L, -1e9);
  for (int i = 0; i < w; ++i)
    for (int o = 0; o < 2; ++o) {
      double mn = 1e9, mx = -1e9;
      for (int j = 0; j < R.L; ++j) {
        double a, b;
        extent(R, j, i + o * f, a, b);
        slo[(2 * i + o) * R.L + j] = a; shi[(2 * i + o) * R.L + j] = b;
        mn = std::min(mn, a); mx = std::max(mx, b);
      }
      lo1[2 * i + o] = mn; hi1[2 * i + o] = mx;
    }
  const double rowtop = R.c + R.L * R.s;      // highest point of row 0 when y0 = 0
  std::vector<double> ys;
  for (int k = 1; (k - 1) * pitch + rowtop <= H + 1e-12; ++k) {
    const double room = H - (k - 1) * pitch - rowtop;
    if ((k + 2) * R.L + w * h < best.count - 0 && !partial) continue;
    ys.clear();
    ys.push_back(0);
    ys.push_back(room);
    for (int i = 0; i < w; ++i)
      for (int o = 0; o < 2; ++o) {
        double u = std::ceil(lo1[2 * i + o]) - lo1[2 * i + o];       // makes floor(below) tick over
        for (double y = u; y <= std::min(room, u + 2.0); y += 1.0) if (y >= 0) ys.push_back(y + 1e-11);
        double top = H - (k - 1) * pitch - hi1[2 * i + o];
        double v = top - std::floor(top);
        for (double y = v; y <= std::min(room, v + 2.0); y += 1.0) if (y >= 0) ys.push_back(y - 1e-11);
      }
    for (double y0 : ys) {
      if (y0 < -1e-12 || y0 > room + 1e-12) continue;
      auto below = [&](int i, int o, int a, int b) {
        double lo = y0 + lo1[2 * i + o];
        for (int j = a; j < b; ++j) lo = std::min(lo, slo[(2 * i + o) * R.L + j] + y0 - pitch);
        return std::max(0, (int)std::floor(lo + 1e-12));
      };
      auto above = [&](int i, int o, int a, int b) {
        double hi = y0 + (k - 1) * pitch + hi1[2 * i + o];
        for (int j = a; j < b; ++j) hi = std::max(hi, shi[(2 * i + o) * R.L + j] + y0 + k * pitch);
        return std::max(0, (int)std::floor(H - hi + 1e-12));
      };
      // column offsets: 0 for columns < p, f for columns >= p
      int c0 = 0;
      for (int i = 0; i < w; ++i) c0 += below(i, 1, 0, 0) + above(i, 1, 0, 0);
      int bestp = 0, bc = c0, cur = c0;
      for (int p = 1; p <= w; ++p) {
        cur += below(p - 1, 0, 0, 0) + above(p - 1, 0, 0, 0) - below(p - 1, 1, 0, 0) - above(p - 1, 1, 0, 0);
        if (cur > bc) { bc = cur; bestp = p; }
      }
      int total = k * R.L + bc;
      Shape sh;
      sh.k = k; sh.p = bestp; sh.y0 = y0; sh.th = th; sh.count = total;
      if (partial && total + 4 >= best.count) {
        // one shorter row below (squares [ba,bb)) and one above ([ta,tb)), offsets kept
        for (int side = 0; side < 2; ++side) {
          int base = 0;
          for (int i = 0; i < w; ++i) base += side ? above(i, i >= bestp, 0, 0) : below(i, i >= bestp, 0, 0);
          int gain = 0, ga = 0, gb = 0;
          for (int a = 0; a < R.L; ++a)
            for (int b = a + 1; b <= R.L; ++b) {
              bool fits = true;
              for (int j = a; j < b && fits; ++j) {
                if (!side) fits = y0 - pitch + j * R.s >= -1e-12;
                else fits = y0 + k * pitch + j * R.s + R.s + R.c <= H + 1e-12;
              }
              if (!fits) continue;
              int v = 0;
              for (int i = 0; i < w; ++i) v += side ? above(i, i >= bestp, a, b) : below(i, i >= bestp, a, b);
              int g = v + (b - a) - base;
              if (g > gain) { gain = g; ga = a; gb = b; }
            }
          sh.count += gain;
          if (side) { sh.ta = ga; sh.tb = gb; } else { sh.ba = ga; sh.bb = gb; }
        }
      }
      if (sh.count > best.count) best = sh;
    }
  }
}

static std::vector<double> build(int w, int h, double f, const Shape& S, int want) {
  Row R;
  R.W = w + f; R.L = w + 1;
  R.s = std::sin(S.th); R.c = std::cos(S.th);
  const double H = h + f, pitch = 1.0 / R.c;
  std::vector<double> tilted, axis;
  auto square = [&](int j, double y) {          // square j of a row based at height y
    const double bx = R.s + j * R.c, by = y + j * R.s;
    tilted.insert(tilted.end(), {bx + (R.c - R.s) / 2, by + (R.s + R.c) / 2, S.th});
  };
  for (int r = 0; r < S.k; ++r)
    for (int j = 0; j < R.L; ++j) square(j, S.y0 + r * pitch);
  for (int j = S.ba; j < S.bb; ++j) square(j, S.y0 - pitch);
  for (int j = S.ta; j < S.tb; ++j) square(j, S.y0 + S.k * pitch);
  for (int i = 0; i < w; ++i) {
    const int o = i >= S.p;
    const double x = i + o * f;
    double lo = 1e9, hi = -1e9;
    for (size_t q = 0; q < tilted.size(); q += 3) {
      const double bx = tilted[q] - (R.c - R.s) / 2, by = tilted[q + 1] - (R.s + R.c) / 2;
      const int j = (int)std::lround((bx - R.s) / R.c);
      double a, b;
      extent(R, j, x, a, b);
      if (a > 1e8) continue;
      const double base = by - j * R.s;
      lo = std::min(lo, base + a); hi = std::max(hi, base + b);
    }
    const int nb = std::max(0, (int)std::floor(lo + 1e-12)), na = std::max(0, (int)std::floor(H - hi + 1e-12));
    for (int m = 0; m < nb; ++m) axis.insert(axis.end(), {x + 0.5, m + 0.5, 0.0});
    for (int m = 0; m < na; ++m) axis.insert(axis.end(), {x + 0.5, H - m - 0.5, 0.0});
  }
  std::vector<double> out = tilted;
  out.insert(out.end(), axis.begin(), axis.end());
  if ((int)(out.size() / 3) < want) return {};
  out.resize(3 * want);
  return out;
}

int main(int argc, char** argv) {
  if (argc < 3) { std::fprintf(stderr, "usage: families LIBRARY.txt OUT.jsonl [partial]\n"); return 2; }
  const bool partial = argc > 3;
  std::vector<double> lib((MW + 1) * (MW + 1) * (MD + 1), 9.0);
  FILE* in = std::fopen(argv[1], "r");
  if (!in) { std::perror(argv[1]); return 1; }
  int w, h, d, a, b, c, e; double f, x, y;
  while (std::fscanf(in, "%d %d %d %lf %lf %lf %d %d %d %d", &w, &h, &d, &f, &x, &y, &a, &b, &c, &e) == 10) {
    double& v = lib[(w * (MW + 1) + h) * (MD + 1) + d];
    v = std::min(v, f);
  }
  std::fclose(in);
  FILE* out = std::fopen(argv[2], "w");
  std::mutex mu;
  std::atomic<int> next(0), found(0);
  std::vector<std::thread> pool;
  const int nt = std::max(1u, std::thread::hardware_concurrency());
  for (int t = 0; t < nt; ++t)
    pool.emplace_back([&] {
      for (int job; (job = next++) < MW * MW;) {
        const int w = job / MW + 1, h = job % MW + 1;
        std::vector<double> have(MD + 2, 9.0);
        for (int d = 1; d <= MD; ++d) have[d] = lib[(w * (MW + 1) + h) * (MD + 1) + d];
        for (int d = MD; d > 1; --d) have[d - 1] = std::min(have[d - 1], have[d]);   // fewer squares fit too
        auto surplus = [&](double f, Shape& S) { S = Shape(); best_for(w, h, f, partial, S); return S.count - w * h; };
        Shape top;
        const int dmax = std::min(MD, surplus(0.9999, top));
        for (int d = 1; d <= dmax; ++d) {
          const double target = std::min(have[d], 0.9999) - 2e-5;
          Shape S;
          if (target < 0.45 || surplus(target, S) < d) continue;
          double lo = 0.45, hi = target;
          Shape at = S;
          for (int it = 0; it < 26; ++it) {
            const double mid = (lo + hi) / 2;
            Shape M;
            if (surplus(mid, M) >= d) { hi = mid; at = M; } else lo = mid;
          }
          std::vector<double> z = build(w, h, hi, at, w * h + d);
          if (z.empty()) continue;
          std::lock_guard<std::mutex> g(mu);
          std::fprintf(out, "{\"w\":%d,\"h\":%d,\"d\":%d,\"f\":%.12f,\"old\":%.12f,\"state\":[", w, h, d, hi, have[d]);
          for (size_t q = 0; q < z.size(); q += 3)
            std::fprintf(out, "%s[%.15f,%.15f,%.15f]", q ? "," : "", z[q], z[q + 1], z[q + 2]);
          std::fprintf(out, "]}\n");
          std::fflush(out);
          ++found;
        }
      }
    });
  for (auto& th : pool) th.join();
  std::fclose(out);
  std::fprintf(stderr, "%d (w,h,d) where the family beats the library\n", (int)found);
  return 0;
}
