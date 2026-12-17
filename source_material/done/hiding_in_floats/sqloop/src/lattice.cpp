// lattice.cpp : tilted lattice with sliding rows inside a frame of axis squares.
//
// Rectangle [0, w+f] x [0, h+f].  Axis candidates: unit cells of the w x h grid,
// columns from index p on shifted by f in x, rows from index q on shifted by f
// in y (p differs between lower and upper half, q between left and right half).
// Tilted candidates: unit squares at angle theta in rows of the tilted frame,
// each row slid by its own amount.  Axis candidates never overlap each other and
// tilted ones never do, so the conflict graph is bipartite and the LARGEST
// packing of the candidates is found exactly (Koenig).  Theta, the slides and the
// thresholds are then searched by hill climbing.
//
//   lattice TARGETS.txt OUT.jsonl SECONDS_PER_TARGET [seed] [keep]
//   TARGETS.txt lines: w h d f_useful rows f_start [theta]
//   (search begins just below f_start; theta, if given, is where most restarts look)
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <random>
#include <thread>
#include <vector>

static const int ROWS = 96;
struct State {
  double th, u0, v0;
  double slide[ROWS];
  int pb, pt, ql, qr;
};
struct Sq { double x, y; };

struct Solver {
  int w, h;
  double f, W, H;
  std::vector<Sq> A, T;
  std::vector<int> head, adj, matchA, matchT, seen, bucket[40 * 40];
  int stamp = 0;

  bool augment(int t) {
    for (int e = head[t]; e < head[t + 1]; ++e) {
      const int a = adj[e];
      if (seen[a] == stamp) continue;
      seen[a] = stamp;
      if (matchA[a] < 0 || augment(matchA[a])) { matchA[a] = t; matchT[t] = a; return true; }
    }
    return false;
  }

  int run(const State& S) {
    W = w + f; H = h + f;
    A.clear(); T.clear();
    for (int bx = 0; bx <= w + 1; ++bx)
      for (int by = 0; by <= h + 1; ++by) bucket[bx * 40 + by].clear();
    auto put = [&](double x, double y) {
      bucket[(int)x * 40 + (int)y].push_back((int)A.size());
      A.push_back({x, y});
    };
    for (int j = 0; j < h; ++j) {
      const int p = 2 * j + 1 <= h ? S.pb : S.pt;
      for (int i = 0; i < w; ++i) {
        const int q = 2 * i + 1 <= w ? S.ql : S.qr;
        const double x = i + 0.5 + (i >= p ? f : 0), y = j + 0.5 + (j >= q ? f : 0);
        bool clash = false;                       // only possible next to the split lines
        const int cx = (int)x, cy = (int)y;
        for (int bx = std::max(0, cx - 1); bx <= cx + 1 && !clash; ++bx)
          for (int by = std::max(0, cy - 1); by <= cy + 1 && !clash; ++by)
            for (int k : bucket[bx * 40 + by])
              if (std::fabs(A[k].x - x) < 1 - 1e-12 && std::fabs(A[k].y - y) < 1 - 1e-12) { clash = true; break; }
        if (!clash) put(x, y);
      }
    }
    const double c = std::cos(S.th), s = std::sin(S.th), r = (c + s) / 2, reach = (1 + c + s) / 2 - 1e-12;
    const int j0 = (int)std::floor(-W * s - S.v0) - 1, j1 = (int)std::ceil(H * c - S.v0) + 1;
    head.clear(); adj.clear();
    for (int j = j0; j <= j1; ++j) {
      const double v = S.v0 + j + 0.5, off = S.u0 + S.slide[((j % ROWS) + ROWS) % ROWS];
      // u interval for which the centre (u c - v s, u s + v c) stays inside
      const double lo = std::max((r + v * s) / c, (r - v * c) / s);
      const double hi = std::min((W - r + v * s) / c, (H - r - v * c) / s);
      for (double u = off + std::ceil(lo - off - 1e-12); u <= hi + 1e-12; u += 1.0) {
        const double x = u * c - v * s, y = u * s + v * c;
        head.push_back((int)adj.size());
        T.push_back({x, y});
        const int cx = (int)x, cy = (int)y;
        for (int bx = std::max(0, cx - 2); bx <= std::min(w + 1, cx + 2); ++bx)
          for (int by = std::max(0, cy - 2); by <= std::min(h + 1, cy + 2); ++by)
            for (int k : bucket[bx * 40 + by]) {
              const double dx = A[k].x - x, dy = A[k].y - y;
              if (std::fabs(dx) < reach && std::fabs(dy) < reach && std::fabs(dx * c + dy * s) < reach &&
                  std::fabs(dy * c - dx * s) < reach)
                adj.push_back(k);
            }
      }
    }
    head.push_back((int)adj.size());
    matchA.assign(A.size(), -1);
    matchT.assign(T.size(), -1);
    if (seen.size() < A.size()) seen.resize(A.size() + 64, 0);
    int m = 0;
    for (int t = 0; t < (int)T.size(); ++t) {
      ++stamp;
      if (head[t] < head[t + 1] && augment(t)) ++m;
    }
    return (int)(A.size() + T.size()) - m;
  }

  // a maximum independent set (Koenig), tilted squares first
  std::vector<double> witness(const State& S, int want) {
    run(S);
    std::vector<char> zt(T.size(), 0), za(A.size(), 0);
    std::vector<int> st;
    for (size_t t = 0; t < T.size(); ++t)
      if (matchT[t] < 0) { zt[t] = 1; st.push_back((int)t); }
    while (!st.empty()) {
      const int t = st.back(); st.pop_back();
      for (int e = head[t]; e < head[t + 1]; ++e) {
        const int a = adj[e];
        if (za[a]) continue;
        za[a] = 1;
        const int u = matchA[a];
        if (u >= 0 && !zt[u]) { zt[u] = 1; st.push_back(u); }
      }
    }
    std::vector<double> out;
    for (size_t t = 0; t < T.size(); ++t)
      if (zt[t]) out.insert(out.end(), {T[t].x, T[t].y, S.th});
    for (size_t a = 0; a < A.size(); ++a)
      if (!za[a]) out.insert(out.end(), {A[a].x, A[a].y, 0.0});
    if ((int)out.size() < 3 * want) return {};
    out.resize(3 * want);
    return out;
  }
};

struct Target { int w, h, d, rows; double useful, have, hint; };

int main(int argc, char** argv) {
  if (argc < 4) { std::fprintf(stderr, "usage: lattice TARGETS OUT SECONDS [seed]\n"); return 2; }
  std::vector<Target> targets;
  FILE* in = std::fopen(argv[1], "r");
  if (!in) { std::perror(argv[1]); return 1; }
  Target g;
  char line[256];
  while (std::fgets(line, sizeof line, in)) {
    g.hint = -1;
    if (std::sscanf(line, "%d %d %d %lf %d %lf %lf", &g.w, &g.h, &g.d, &g.useful, &g.rows, &g.have, &g.hint) >= 6)
      if (g.w <= 36 && g.h <= 36 && g.w >= 2 && g.h >= 2) targets.push_back(g);
  }
  std::fclose(in);
  FILE* out = std::fopen(argv[2], "w");
  const double budget = std::atof(argv[3]);
  const unsigned long seed = argc > 4 ? std::strtoul(argv[4], nullptr, 10) : 1;
  const int keep = argc > 5 ? std::atoi(argv[5]) : 3;
  std::mutex mu;
  std::atomic<int> next(0), won(0), useful(0);
  std::vector<std::thread> pool;
  const int nt = std::max(1u, std::thread::hardware_concurrency());
  for (int t = 0; t < nt; ++t)
    pool.emplace_back([&] {
      for (int job; (job = next++) < (int)targets.size();) {
        const Target T = targets[job];
        std::mt19937_64 rng(seed * 100003 + job);
        auto uni = [&](double a, double b) { return a + (b - a) * (rng() >> 11) * 0x1.0p-53; };
        Solver V;
        V.w = T.w; V.h = T.h;
        const int need = T.w * T.h + T.d;
        const auto t0 = std::chrono::steady_clock::now();
        auto elapsed = [&] { return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count(); };
        // aim just below what is known; keep lowering after every success
        const double first = std::min(T.have, 0.9999) - 2e-4;
        double aim = first, got = -1;
        State best_state, cur;
        std::vector<std::pair<double, State>> finds;      // best of each independent chain
        auto random_state = [&](State& S) {
          S.th = rng() % 4 == 0 ? 0.785398163397448 : uni(0.04, 0.785398163397448);
          if (T.hint > 0 && rng() % 4) S.th = std::min(0.785398163397448, std::max(0.02, T.hint + uni(-0.025, 0.025)));
          S.u0 = uni(0, 1); S.v0 = uni(0, 1);
          const bool rigid = rng() & 1;
          for (double& x : S.slide) x = rigid ? 0 : uni(0, 1);
          S.pb = rng() % (T.w + 1); S.pt = rng() % (T.w + 1);
          S.ql = rng() % (T.h + 1); S.qr = rng() % (T.h + 1);
        };
        auto value = [&](const State& S) {
          V.f = aim;
          const int a = V.run(S);
          double v = a;
          if (a >= need) return 1e9;
          V.f = aim + 0.012; v += 0.3 * std::min(V.run(S), need);
          V.f = aim + 0.05; v += 0.03 * std::min(V.run(S), need + 1);
          return v;
        };
        double curv = -1;
        int stall = 0;
        random_state(cur);
        curv = value(cur);
        while (elapsed() < budget) {
          if (curv >= 1e9) {                    // success: save it and ask for more
            got = aim; best_state = cur;
            double lo = aim - 0.2, hi = aim;          // how low does this very state go?
            for (int it = 0; it < 20; ++it) {
              V.f = (lo + hi) / 2;
              if (V.run(cur) >= need) hi = V.f; else lo = V.f;
            }
            V.f = hi;
            if (V.run(cur) >= need) got = hi;
            aim = got - 2e-4;
            curv = value(cur);
            stall = 0;
            continue;
          }
          State S = cur;
          const double step = std::pow(10.0, uni(-3.7, -0.7));
          switch (rng() % 8) {
            case 0: S.th = std::min(0.785398163397448, std::max(0.02, S.th + uni(-step, step) * 0.5)); break;
            case 1: S.u0 += uni(-step, step); break;
            case 2: S.v0 += uni(-step, step); break;
            case 3:
            case 4: {                                  // slide one occupied row: a nudge or a jump
              const double s = std::sin(S.th), c = std::cos(S.th);
              const int j0 = (int)std::floor(-(T.w + aim) * s - S.v0), j1 = (int)std::ceil((T.h + aim) * c - S.v0);
              const int j = j0 + (int)(rng() % std::max(1, j1 - j0));
              double& x = S.slide[((j % ROWS) + ROWS) % ROWS];
              x = rng() & 1 ? x + uni(-step, step) : uni(0, 1);
              break;
            }
            case 5: { int* p = rng() & 1 ? &S.pb : &S.pt; *p = rng() % 3 ? std::min(T.w, std::max(0, *p + ((rng() & 1) ? 1 : -1))) : (int)(rng() % (T.w + 1)); break; }
            case 6: { int* p = rng() & 1 ? &S.ql : &S.qr; *p = rng() % 3 ? std::min(T.h, std::max(0, *p + ((rng() & 1) ? 1 : -1))) : (int)(rng() % (T.h + 1)); break; }
            default:
              S.th = std::min(0.785398163397448, std::max(0.02, S.th + uni(-0.02, 0.02)));
              S.u0 += uni(-0.2, 0.2); S.v0 += uni(-0.2, 0.2);
          }
          const double v = value(S);
          if (v >= curv - 1e-9) {
            if (v > curv + 1e-9) stall = 0;
            cur = S; curv = v;
          }
          if (++stall > 2500) {
            if (got >= 0) finds.push_back({got, best_state});
            got = -1; aim = first;
            random_state(cur); curv = value(cur); stall = 0;
          }
        }
        if (got >= 0) finds.push_back({got, best_state});
        std::sort(finds.begin(), finds.end(), [](const auto& x, const auto& y) { return x.first < y.first; });
        std::vector<double> kept;
        for (auto& [fv, st] : finds) {
          if ((int)kept.size() >= keep) break;
          bool same = false;
          for (double t : kept) same = same || std::fabs(t - st.th) < 0.004;
          if (same) continue;
          V.f = fv;
          const std::vector<double> z = V.witness(st, need);
          if (z.empty()) continue;
          kept.push_back(st.th);
          std::lock_guard<std::mutex> lk(mu);
          std::fprintf(out, "{\"w\":%d,\"h\":%d,\"d\":%d,\"f\":%.12f,\"useful\":%.12f,\"rows\":%d,\"state\":[",
                       T.w, T.h, T.d, fv, T.useful, T.rows);
          for (size_t q = 0; q < z.size(); q += 3)
            std::fprintf(out, "%s[%.15f,%.15f,%.15f]", q ? "," : "", z[q], z[q + 1], z[q + 2]);
          std::fprintf(out, "]}\n");
          std::fflush(out);
          if (kept.size() == 1) {
            ++won;
            if (fv < T.useful) ++useful;
            std::printf("  (%d,%d,%d) lattice %.6f, useful below %.6f%s\n", T.w, T.h, T.d, fv, T.useful, fv < T.useful ? "  USEFUL" : "");
            std::fflush(stdout);
          }
        }
      }
    });
  for (auto& th : pool) th.join();
  std::fclose(out);
  std::printf("%d of %zu targets reached, %d already below the usefulness threshold\n", (int)won, targets.size(), (int)useful);
  return 0;
}
