// Joint contact tests for the two f78r passages. All indices start at zero.
#include <cstdint>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstring>

namespace {
using Bits = std::uint32_t;
constexpr int MAX_NODES = 64;
constexpr int MAX_EDGES = 64;
constexpr int MAX_UNITS = 32;
constexpr Bits ALL = (1u << 17) - 1;
constexpr int K = 17;
constexpr int Q = 52;

inline Bits rotate(Bits v, int n) {
    return ((v << n) & ALL) | (v >> (17 - n));
}

struct Domains {
    Bits letter[17];
    Bits state[MAX_NODES];
};

struct Edge {
    int a, b, letter, unit, family;
    Bits outside, inside, local;
};

struct Solver {
    int count, nodes, home, residue;
    Bits active;
    const unsigned char* menu;
    Edge edges[MAX_EDGES];
    int target[MAX_NODES];
    int input[17];
    int forward[68][17];
    int reverse[68][MAX_UNITS];
    std::uint64_t attempts[3]{};

    bool propagate(Domains& f) {
        bool more;
        do {
            more = false;
            Bits used = 0;
            for (Bits i = active; i; i &= i - 1) {
                Bits d = f.letter[__builtin_ctz(i)];
                if (!(d & (d - 1))) {
                    if (d & used) return false;
                    used |= d;
                }
            }
            for (Bits i = active; i; i &= i - 1) {
                Bits& d = f.letter[__builtin_ctz(i)];
                if (d & (d - 1)) {
                    if (d & used) more = true;
                    d &= ~used;
                    if (!d) return false;
                }
            }
            for (int i = 0; i < count; ++i) {
                const Edge& e = edges[i];
                Bits& a = f.state[e.a];
                Bits& b = f.state[e.b];
                Bits& d = f.letter[e.letter];
                Bits na = 0, nb = 0, nd = 0;
                for (Bits states = a; states; states &= states - 1) {
                    int s = __builtin_ctz(states);
                    Bits allowed = d & rotate(b,17-s) & (e.local | rotate(e.outside,17-s));
                    if (!allowed) continue;
                    na |= 1u << s;
                    nb |= rotate(allowed,s);
                    nd |= allowed;
                }
                if (!na) return false;
                if (na != a || nb != b || nd != d) more = true;
                a = na;
                b = nb;
                d = nd;
            }
        } while (more);
        return true;
    }

    bool realize(int i) {
        if (i == count) return true;
        const Edge& e = edges[i];
        const int from = target[e.a];
        const int letter = input[e.letter];
        const int known = forward[from][letter];
        if (known >= 0) {
            const Edge& prior = edges[known];
            if (prior.unit != e.unit) return false;
            if (e.b < 2 && target[e.b] != target[prior.b]) return false;
            target[e.b] = target[prior.b];
            return realize(i+1);
        }
        if (reverse[from][e.family] >= 0) return false;
        const unsigned char* choices = menu+136*e.unit;
        for (int p = letter; p < 68; p += 17) {
            int j = (from+p+68-home)%68;
            if (e.b < 2 && j != target[e.b]) continue;
            if (!choices[j] && !choices[68+p]) continue;
            target[e.b] = j;
            forward[from][letter] = i;
            reverse[from][e.family] = i;
            if (realize(i+1)) return true;
            forward[from][letter] = -1;
            reverse[from][e.family] = -1;
        }
        return false;
    }

    bool solve(Domains f) {
        ++attempts[0];
        if (!propagate(f)) return false;
        int choice = -1, few = 18;
        for (Bits i = active; i; i &= i-1) {
            int c = __builtin_ctz(i);
            int k = __builtin_popcount(f.letter[c]);
            if (k > 1 && k < few) {
                choice = c;
                few = k;
            }
        }
        if (choice >= 0) {
            Bits bits = f.letter[choice];
            for (; bits; bits &= bits-1) {
                f.letter[choice] = bits & -bits;
                if (solve(f)) return true;
            }
            return false;
        }
        ++attempts[1];
        for (int j = 0; j < 17; ++j) {
            input[j] = (active >> j) & 1 ? (__builtin_ctz(f.letter[j])+residue)%17 : -1;
        }
        for (home = residue; home < 68; home += 17) {
            ++attempts[2];
            if (realize(0)) return true;
        }
        return false;
    }

    int test(bool forced, bool fixed, int restrict_home) {
        std::memset(forward,-1,sizeof(forward));
        std::memset(reverse,-1,sizeof(reverse));
        target[0] = K;
        target[1] = Q;
        for (residue = 0; residue < 17; ++residue) {
            if (restrict_home >= 0 && residue != restrict_home%17) continue;
            Domains f{};
            for (int i = 0; i < 17; ++i)
                f.letter[i] = fixed ? 1u << ((i+17-residue)%17) : ALL;
            for (int j = 2; j < nodes; ++j) f.state[j] = forced ? (ALL & ~3u) : ALL;
            f.state[0] = 1u;
            f.state[1] = 2u;
            for (int j = 0; j < count; ++j) {
                Edge& e = edges[j];
                e.local = rotate(e.inside,17-residue);
            }
            if (solve(f)) return home+1;
        }
        return 0;
    }
};
}

extern "C" int feasible(int n, int nodes, int units, const int* words, const unsigned char* menu,
                       int forced, int fixed, int restrict_home, int* result, std::uint64_t* attempts) {
    if (n <= 0 || n > MAX_EDGES || nodes < 2 || nodes > MAX_NODES || units > MAX_UNITS) return -1;
    Solver s{};
    s.nodes = nodes;
    s.count = n;
    s.menu = menu;
    int seen = 2;
    for (int j=0; j<n; ++j) {
        auto row = words+5*j;
        Edge& e = s.edges[j];
        e.a=row[0]; e.b=row[1]; e.letter=row[2]; e.unit=row[3]; e.family=row[4];
        if (e.a<0 || e.a>=seen || e.b<0 || e.b>=nodes || e.b==e.a ||
            e.letter<0 || e.letter>=17 || e.unit<0 || e.unit>=units ||
            e.family<0 || e.family>=MAX_UNITS) return -1;
        if (e.b>=2 && e.b!=seen++) return -1;
        s.active|=1u<<e.letter;
        const unsigned char* m=menu+136*e.unit;
        for (int t=0;t<68;++t) {
            if (m[t]) e.outside |= 1u<<(t%17);
            if (m[t+68]) e.inside |= 1u<<(t%17);
        }
    }
    if (seen!=nodes) return -1;
    int ok=s.test(forced,fixed,restrict_home);
    std::copy(s.attempts,s.attempts+3,attempts);
    if (ok) {
        std::copy(s.input,s.input+17,result);
        std::copy(s.target,s.target+nodes,result+17);
    }
    return ok;
}
