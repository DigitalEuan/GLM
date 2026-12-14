// gadgets.cpp : rectangle "gadgets" cropped from known packings, and the exact
// knapsack that chains them along a diagonal fault in a unit grid.
//
// A gadget (w, h, d, f) is a set of w*h + d unit squares inside the rectangle
// [0, w+f] x [0, h+f], 0 <= f < 1.  Chained from top-left to bottom-right through a
// K x K grid whose upper-right part is shifted by (F, F), gadgets with f <= F add
// their surpluses:      s(K*K + sum d)  <=  K + F,
// provided sum(w + bx) <= K and sum(h + by) <= K, where (bx, by) is a one-cell
// buffer between neighbours that may be dropped when their tips cannot collide.
// Idea: Chris Deotte's multi-gadget fault DP (Kaggle), seen via the public code of
// tiagocabo/kaggle-squares-in-squares.  This is an independent implementation.
//
//   gadgets DONORS.bin TARGETS.txt OUT.jsonl [maxoffset]
//
// DONORS.bin : int32 count; per donor int32 n, then 3n float64 (x, y, theta),
//              normalised so that the bounding box starts at (0, 0).
// TARGETS.txt: lines "n bestL"
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <mutex>
#include <thread>
#include <vector>

static const int MW = 31;       // largest gadget side
static const int MD = 96;       // largest surplus kept
static const double FMAX = 0.9999999;

struct Donor { int n; std::vector<double> z; };

struct Entry {                  // one gadget candidate
  double f, brc, tlc;           // bloat; clearance of bottom-right and top-left tips
  int donor, sym, ox, oy;
};

// Pareto lists per (w, h, d)
struct Lib {
  std::vector<std::vector<Entry>> cell;
  Lib() : cell((MW + 1) * (MW + 1) * (MD + 1)) {}
  static int key(int w, int h, int d) { return (w * (MW + 1) + h) * (MD + 1) + d; }
  static bool canonical(const Entry& a, const Entry& b) {
    if (a.donor != b.donor) return a.donor < b.donor;
    if (a.sym != b.sym) return a.sym < b.sym;
    if (a.ox != b.ox) return a.ox < b.ox;
    return a.oy < b.oy;
  }
  static bool same_value(const Entry& a, const Entry& b) {
    return std::fabs(a.f - b.f) <= 1e-12 &&
           std::fabs(a.brc - b.brc) <= 1e-12 &&
           std::fabs(a.tlc - b.tlc) <= 1e-12;
  }
  void offer(int w, int h, int d, const Entry& e) {
    auto& v = cell[key(w, h, d)];
    for (const Entry& o : v) {
      if (o.f <= e.f + 1e-12 && o.brc >= e.brc - 1e-12 && o.tlc >= e.tlc - 1e-12 &&
          (!same_value(o, e) || !canonical(e, o))) return;
    }
    size_t k = 0;
    for (size_t i = 0; i < v.size(); ++i)
      if (!(e.f <= v[i].f + 1e-12 && e.brc >= v[i].brc - 1e-12 && e.tlc >= v[i].tlc - 1e-12)) v[k++] = v[i];
    v.resize(k);
    v.push_back(e);
    std::sort(v.begin(), v.end(), [](const Entry& a, const Entry& b) {
      if (a.f != b.f) return a.f < b.f;
      if (a.brc != b.brc) return a.brc > b.brc;
      if (a.tlc != b.tlc) return a.tlc > b.tlc;
      return canonical(a, b);
    });
    if (v.size() > 8) v.resize(8);  // deterministic bounded Pareto list
  }
};

struct Box { double xlo, xhi, ylo, yhi; };

static void symmetric(const Donor& D, int sym, std::vector<Box>& out) {
  // bit 0: transpose, bit 1: mirror x, bit 2: mirror y ; result starts at (0,0)
  out.resize(D.n);
  double mx = -1e300, my = -1e300, Mx = -1e300, My = -1e300;
  for (int i = 0; i < D.n; ++i) {
    double x = D.z[3 * i], y = D.z[3 * i + 1], a = D.z[3 * i + 2];
    double h = 0.5 * (std::fabs(std::cos(a)) + std::fabs(std::sin(a)));
    if (sym & 1) std::swap(x, y);
    out[i] = {x - h, x + h, y - h, y + h};
    Mx = std::max(Mx, x + h); My = std::max(My, y + h);
  }
  mx = 1e300; my = 1e300;
  for (auto& b : out) {
    if (sym & 2) b = {Mx - b.xhi, Mx - b.xlo, b.ylo, b.yhi};
    if (sym & 4) b = {b.xlo, b.xhi, My - b.yhi, My - b.ylo};
    mx = std::min(mx, b.xlo); my = std::min(my, b.ylo);
  }
  for (auto& b : out) { b.xlo -= mx; b.xhi -= mx; b.ylo -= my; b.yhi -= my; }
}

static void extract(const Donor& D, int id, int maxoff, Lib& lib) {
  std::vector<Box> all, sub;
  std::vector<std::pair<double, int>> order;
  for (int sym = 0; sym < 8; ++sym) {
    symmetric(D, sym, all);
    for (int ox = 0; ox <= maxoff; ++ox)
      for (int oy = 0; oy <= maxoff; ++oy) {
        sub.clear();
        for (const Box& b : all)
          if (b.xlo >= ox - 1e-9 && b.ylo >= oy - 1e-9 && b.xlo < ox + MW + 1 && b.ylo < oy + MW + 1)
            sub.push_back({b.xlo - ox, b.xhi - ox, b.ylo - oy, b.yhi - oy});
        int m = (int)sub.size();
        if (m < 2) continue;
        std::vector<int> narrow, cand;
        for (int w = 1; w <= MW; ++w) {
          narrow.clear();
          for (int i = 0; i < m; ++i) if (sub[i].xhi - w < FMAX) narrow.push_back(i);
          if ((int)narrow.size() < w + 1) continue;
          for (int h = 1; h <= MW; ++h) {
            const int base = w * h;
            if (base + 1 > (int)narrow.size()) break;
            order.clear();
            for (int i : narrow) {
              double r = std::max(std::max(sub[i].xhi - w, sub[i].yhi - h), 0.0);
              if (r < FMAX) order.push_back({r, i});
            }
            if ((int)order.size() < base + 1) continue;
            std::sort(order.begin(), order.end());
            double brc = 1.0, tlc = 1.0;
            const int top = std::min((int)order.size(), base + MD);
            for (int k = 0; k < top; ++k) {
              const Box& b = sub[order[k].second];
              if (b.xhi > w + 1e-9) brc = std::min(brc, std::max(b.ylo, 0.0));
              if (b.yhi > h + 1e-9) tlc = std::min(tlc, std::max(b.xlo, 0.0));
              const int d = k + 1 - base;
              if (d < 1) continue;
              if (k + 1 < (int)order.size() && order[k + 1].first <= order[k].first + 1e-12) continue;
              lib.offer(w, h, d, {order[k].first, brc, tlc, id, sym, ox, oy});
            }
          }
        }
      }
  }
}

// ------------------------------------------------------------------ the knapsack
struct Flat { int w, h, d; Entry e; };

struct Step { short w, h, tl, br, d, mode, pb; int entry; };

struct DP {
  int val[MW + 1][MW + 1][2];
  Step par[MW + 1][MW + 1][2];
};

static std::vector<Flat> flat;                       // all entries, sorted by f
static std::vector<double> fvals;                    // distinct bloats

static void solve(double F, DP& dp) {
  static thread_local std::vector<int> bd, be;       // best d and entry per (w,h,tl,br)
  bd.assign((MW + 1) * (MW + 1) * 4, 0);
  be.assign((MW + 1) * (MW + 1) * 4, -1);
  for (int k = 0; k < (int)flat.size() && flat[k].e.f <= F + 1e-13; ++k) {
    const Flat& g = flat[k];
    int tl = g.e.tlc >= F - 1e-12, br = g.e.brc >= F - 1e-12;
    int key = (g.w * (MW + 1) + g.h) * 4 + tl * 2 + br;
    if (g.d > bd[key]) { bd[key] = g.d; be[key] = k; }
  }
  struct T { int w, h, tl, br, d, e; };
  std::vector<T> types;
  for (int w = 1; w <= MW; ++w)
    for (int h = 1; h <= MW; ++h)
      for (int fl = 0; fl < 4; ++fl) {
        int key = (w * (MW + 1) + h) * 4 + fl;
        if (be[key] >= 0) types.push_back({w, h, fl >> 1, fl & 1, bd[key], be[key]});
      }
  for (int W = 0; W <= MW; ++W)
    for (int H = 0; H <= MW; ++H) { dp.val[W][H][0] = dp.val[W][H][1] = -1000000; }
  for (int W = 1; W <= MW; ++W)
    for (int H = 1; H <= MW; ++H)
      for (const T& t : types) {
        if (t.w > W || t.h > H) continue;
        int b = t.br;
        if (t.w == W && t.h == H && t.d > dp.val[W][H][b]) {
          dp.val[W][H][b] = t.d;
          dp.par[W][H][b] = {(short)t.w, (short)t.h, (short)t.tl, (short)t.br, (short)t.d, -1, 0, t.e};
        }
        for (int mode = 0; mode < 3; ++mode) {       // 0: touching, 1: buffer column, 2: buffer row
          int W0 = W - t.w - (mode == 1), H0 = H - t.h - (mode == 2);
          if (W0 < 1 || H0 < 1) continue;
          for (int pb = 0; pb < 2; ++pb) {
            if (mode == 0 && !(pb || t.tl)) continue;
            int v = dp.val[W0][H0][pb];
            if (v < 0) continue;
            if (v + t.d > dp.val[W][H][b]) {
              dp.val[W][H][b] = v + t.d;
              dp.par[W][H][b] = {(short)t.w, (short)t.h, (short)t.tl, (short)t.br, (short)t.d, (short)mode, (short)pb, t.e};
            }
          }
        }
      }
}

static int bestD(const DP& dp, int K, int* W, int* H, int* B) {
  int best = 0;
  for (int w = 1; w <= std::min(K, MW); ++w)
    for (int h = 1; h <= std::min(K, MW); ++h)
      for (int b = 0; b < 2; ++b)
        if (dp.val[w][h][b] > best) { best = dp.val[w][h][b]; if (W) { *W = w; *H = h; *B = b; } }
  return best;
}

int main(int argc, char** argv) {
  if (argc < 4) { std::fprintf(stderr, "usage: gadgets DONORS.bin TARGETS.txt OUT.jsonl [maxoffset]\n"); return 2; }
  const int maxoff = argc > 4 ? std::atoi(argv[4]) : 0;
  FILE* fh = std::fopen(argv[1], "rb");
  if (!fh) { std::perror(argv[1]); return 1; }
  int32_t count;
  if (std::fread(&count, 4, 1, fh) != 1) return 1;
  std::vector<Donor> donors(count);
  for (auto& d : donors) {
    int32_t n;
    if (std::fread(&n, 4, 1, fh) != 1) return 1;
    d.n = n; d.z.resize(3 * n);
    if (std::fread(d.z.data(), 8, 3 * n, fh) != (size_t)(3 * n)) return 1;
  }
  std::fclose(fh);
  const int nt = std::max(1u, std::thread::hardware_concurrency());
  std::vector<Lib> libs(nt);
  std::atomic<int> next(0);
  std::vector<std::thread> pool;
  for (int t = 0; t < nt; ++t)
    pool.emplace_back([&, t] {
      for (int i; (i = next++) < count;) extract(donors[i], i, maxoff, libs[t]);
    });
  for (auto& th : pool) th.join();
  Lib& lib = libs[0];
  for (int t = 1; t < nt; ++t)
    for (int w = 1; w <= MW; ++w)
      for (int h = 1; h <= MW; ++h)
        for (int d = 1; d <= MD; ++d)
          for (const Entry& e : libs[t].cell[Lib::key(w, h, d)]) lib.offer(w, h, d, e);
  for (int w = 1; w <= MW; ++w)
    for (int h = 1; h <= MW; ++h)
      for (int d = 1; d <= MD; ++d)
        for (const Entry& e : lib.cell[Lib::key(w, h, d)]) flat.push_back({w, h, d, e});
  std::sort(flat.begin(), flat.end(), [](const Flat& a, const Flat& b) {
    if (a.e.f != b.e.f) return a.e.f < b.e.f;
    if (a.w != b.w) return a.w < b.w;
    if (a.h != b.h) return a.h < b.h;
    if (a.d != b.d) return a.d < b.d;
    if (a.e.donor != b.e.donor) return a.e.donor < b.e.donor;
    if (a.e.sym != b.e.sym) return a.e.sym < b.e.sym;
    if (a.e.ox != b.e.ox) return a.e.ox < b.e.ox;
    return a.e.oy < b.e.oy;
  });
  for (const Flat& g : flat) if (fvals.empty() || g.e.f > fvals.back() + 1e-12) fvals.push_back(g.e.f);
  std::fprintf(stderr, "%d donors, %zu gadget entries, %zu distinct bloats\n", count, flat.size(), fvals.size());

  if (const char* dump = std::getenv("DUMP")) {       // write the library itself
    FILE* d = std::fopen(dump, "w");
    for (const Flat& g : flat)
      std::fprintf(d, "%d %d %d %.15f %.15f %.15f %d %d %d %d\n", g.w, g.h, g.d, g.e.f, g.e.brc, g.e.tlc, g.e.donor, g.e.sym, g.e.ox, g.e.oy);
    std::fclose(d);
  }
  std::vector<std::pair<int, double>> targets;
  fh = std::fopen(argv[2], "r");
  int n; double L;
  while (std::fscanf(fh, "%d %lf", &n, &L) == 2) targets.push_back({n, L});
  std::fclose(fh);
  if (const char* need = std::getenv("NEED")) {
    // For every gadget type (w, h, d): the largest bloat at which one such gadget,
    // appended behind the best chain already available, would improve some row.
    std::vector<double> useful((MW + 1) * (MW + 1) * (MD + 1), -1.0);
    std::vector<int> gain((MW + 1) * (MW + 1) * (MD + 1), 0);
    DP* dp = new DP;
    for (auto& t : targets) {
      int K = (int)std::floor(std::sqrt((double)t.first - 0.5)), D = t.first - K * K;
      double F = std::min(t.second - K - 2e-8, FMAX);
      if (F <= 0 || D < 1 || K > MW) continue;
      solve(F, *dp);
      static int pre[MW + 2][MW + 2];
      for (int W = 0; W <= MW; ++W)
        for (int H = 0; H <= MW; ++H) {
          int v = 0;
          if (W && H) v = std::max(std::max(dp->val[W][H][0], dp->val[W][H][1]), std::max(pre[W - 1][H], pre[W][H - 1]));
          pre[W][H] = std::max(v, 0);
        }
      for (int w = 1; w <= K; ++w)
        for (int h = 1; h <= K; ++h) {
          int R = 0;
          if (K - w - 1 >= 0) R = std::max(R, pre[K - w - 1][K - h]);
          if (K - h - 1 >= 0) R = std::max(R, pre[K - w][K - h - 1]);
          for (int d = std::max(1, D - R); d <= MD; ++d) {
            int k = Lib::key(w, h, d);
            if (F > useful[k]) useful[k] = F;
            ++gain[k];
          }
        }
    }
    FILE* o = std::fopen(need, "w");
    for (int w = 1; w <= MW; ++w)
      for (int h = 1; h <= MW; ++h)
        for (int d = 1; d <= MD; ++d)
          if (useful[Lib::key(w, h, d)] > 0)
            std::fprintf(o, "%d %d %d %.15f %d\n", w, h, d, useful[Lib::key(w, h, d)], gain[Lib::key(w, h, d)]);
    std::fclose(o);
    delete dp;
  }
  FILE* out = std::fopen(argv[3], "w");
  std::mutex mu;
  std::atomic<int> tn(0), found(0);
  pool.clear();
  for (int t = 0; t < nt; ++t)
    pool.emplace_back([&] {
      std::map<int, std::vector<int>> cache;          // bloat index -> best D per K
      DP* dp = new DP;
      auto reach = [&](int idx) -> const std::vector<int>& {
        auto it = cache.find(idx);
        if (it != cache.end()) return it->second;
        solve(fvals[idx], *dp);
        std::vector<int> r(33, 0);
        for (int K = 1; K <= 32; ++K) r[K] = bestD(*dp, K, 0, 0, 0);
        return cache.emplace(idx, r).first->second;
      };
      for (int i; (i = tn++) < (int)targets.size();) {
        int n = targets[i].first; double best = targets[i].second;
        // s(n) <= K + F with K*K < n; try the largest K (the natural one) and one below
        int K0 = (int)std::floor(std::sqrt((double)n - 0.5));
        for (int K = K0; K >= std::max(1, K0 - 1); --K) {
          int D = n - K * K;
          double want = best - K - 2e-8;
          if (want <= 0 || D < 1) continue;
          int hi = (int)(std::upper_bound(fvals.begin(), fvals.end(), std::min(want, FMAX)) - fvals.begin()) - 1;
          if (hi < 0 || reach(hi)[K] < D) continue;
          int lo = -1;                                 // reach(lo) < D <= reach(hi)
          while (hi - lo > 1) { int mid = (lo + hi) / 2; if (reach(mid)[K] >= D) hi = mid; else lo = mid; }
          double F = fvals[hi];
          solve(F, *dp);
          int W = 0, H = 0, B = 0, got = bestD(*dp, K, &W, &H, &B);
          std::vector<Step> chain;
          while (true) {
            Step s = dp->par[W][H][B];
            chain.push_back(s);
            if (s.mode < 0) break;
            int W0 = W - s.w - (s.mode == 1), H0 = H - s.h - (s.mode == 2);
            W = W0; H = H0; B = s.pb;
          }
          std::reverse(chain.begin(), chain.end());
          std::lock_guard<std::mutex> g(mu);
          std::fprintf(out, "{\"n\":%d,\"K\":%d,\"F\":%.15f,\"old\":%.15f,\"surplus\":%d,\"chain\":[", n, K, F, best, got);
          for (size_t c = 0; c < chain.size(); ++c) {
            const Flat& g2 = flat[chain[c].entry];
            std::fprintf(out, "%s{\"w\":%d,\"h\":%d,\"d\":%d,\"mode\":%d,\"f\":%.15f,\"donor\":%d,\"sym\":%d,\"ox\":%d,\"oy\":%d}",
                         c ? "," : "", g2.w, g2.h, g2.d, chain[c].mode, g2.e.f, g2.e.donor, g2.e.sym, g2.e.ox, g2.e.oy);
          }
          std::fprintf(out, "]}\n");
          std::fflush(out);
          ++found;
          break;
        }
      }
      delete dp;
    });
  for (auto& th : pool) th.join();
  std::fclose(out);
  std::fprintf(stderr, "%d improved targets\n", (int)found);
  return 0;
}
