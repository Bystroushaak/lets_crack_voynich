// Four-valued constraints for one small physical disc. The first command
// can come from any position. Subsequent commands have a known address.
// Every failed walk yields a necessary cut valid for all partitions.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <vector>

namespace {
using u8 = std::uint8_t;
using i8 = std::int8_t;
using u64 = std::uint64_t;
using Wide = unsigned __int128;
using Value = std::array<u8, 68>;
using Menu = std::array<i8, 4>;
constexpr Wide first = (~Wide(0)) / 15;

int weight(Wide v) {
    return __builtin_popcountll(u64(v)) + __builtin_popcountll(u64(v >> 64));
}

int lowest(Wide v) {
    return u64(v) ? __builtin_ctzll(u64(v)) : 64 + __builtin_ctzll(u64(v >> 64));
}

Wide present(Wide v) {
    v |= v >> 1;
    return (v | (v >> 2)) & first;
}

Wide pick(Wide domain) {
    Wide selected = 0;
    for (int i=0; i<4; ++i) {
        const Wide v = domain & (first << i);
        selected |= v;
        domain &= ~((v >> i)*15);
    }
    return selected;
}

// One nibble per command variable. All clauses are disjunctions of equalities.
Wide solve(const std::vector<Wide>& constraints, Wide domain) {
    while (true) {
        const Wide old = domain;
        Wide best = 0;
        int cost = 200;
        for (const Wide c: constraints) {
            const Wide live = domain & c;
            if (!live) return 0;
            const Wide fields = present(live);
            if (fields & ~present(domain^live)) continue;
            if (!(fields & (fields-1))) {
                domain = (domain & ~(fields*15)) | live;
                continue;
            }
            const int n = weight(live);
            if (n < cost) {
                best=live;
                cost=n;
            }
        }
        if (domain!=old) continue;
        if (!best) return pick(domain);
        const Wide bit=best & -best;
        const Wide field=Wide(15) << (lowest(bit)&~3);
        if (const Wide found=solve(constraints,(domain&~field)|bit)) return found;
        domain ^= bit;
    }
}

struct Row {
    Menu values;
    u8 ok;
};

struct Edge {
    u8 pos;
    u8 values;
};

struct Clause {
    u8 anywhere=0;
    std::vector<Edge> terms;

    Wide apply(const u8* shifts, Wide slots) const {
        Wide out = slots * anywhere;
        for (Edge e: terms) out |= Wide(e.values) << shifts[e.pos];
        return out;
    }
};

struct Pair {
    Wide places;
    u8 values;
    u8 count;
};

struct Walk {
    const std::int32_t* offsets;
    int count;
    std::vector<Row> rows;
    std::vector<int> many;
    std::vector<Clause> required;
    bool possible=true;

    Walk(const std::int32_t* indices,int n,const i8* table):offsets(indices),count(n) {
        rows.resize(offsets[count]);
        for (Row& r:rows) {
            r.ok=0;
            for (int j=0;j<4;++j) {
                r.values[j]=*table++;
                if (r.values[j]>=0) r.ok |= 1U << j;
            }
            if (!r.ok) possible=false;
        }
        if (!possible) return;
        // Every adjacent pair must have a passable edge. Keep only the
        // inclusion-minimal clauses, before merging physical positions.
        std::array<bool,16> initial{};
        std::vector<Pair> edges;
        for (int i=0;i<count;++i) {
            int a=offsets[i], b=offsets[i+1];
            initial[rows[a].ok]=true;
            if (a+1<b) many.push_back(i);
            for (int t=a;t<b-1;++t) {
                u8 next=rows[t+1].ok;
                if (next==15) continue;
                Wide positions=0;
                for (i8 v:rows[t].values)
                    if (v>=0) positions|=Wide(1)<<v;
                edges.push_back({positions,next,u8(weight(positions)*weight(next))});
            }
        }
        std::sort(edges.begin(),edges.end(),[](Pair a, Pair b){
            if (a.count!=b.count) return a.count<b.count;
            if (a.places!=b.places) return a.places<b.places;
            return a.values<b.values;
        });
        std::vector<Pair> kept;
        for (const Pair& p:edges) {
            if (std::any_of(kept.begin(),kept.end(),[&](const Pair& q){
                    return !(q.values & ~p.values) && !(q.places & ~p.places);
                })) continue;
            kept.push_back(p);
            Clause c;
            for (Wide a=p.places;a;a&=a-1)
                c.terms.push_back({u8(lowest(a)),p.values});
            required.push_back(std::move(c));
        }
        for (int i=1;i<16;++i) {
            if (!initial[i]) continue;
            bool need=true;
            for (int j=1;j<i;++j)
                if (initial[j] && !(j&~i)) need=false;
            if (need) required.push_back({u8(i),{}});
        }
    }

    // Exclude the current cut in the layered graph of available commands.
    // A solution must either start somewhere else or first cross from a
    // currently reached vertex to a currently unreachable one.
    void learn(const Value& choice,int used,int i) {
        const int from=offsets[i], to=offsets[i+1];
        int active=rows[from].ok & used;
        assert(active);
        Clause bad;
        bad.anywhere=rows[from].ok & ~active;
        for (int t=from;t+1<to;++t) {
            int next=0;
            for(int j=0;j<4;++j)
                if (active & (1<<j)) next |= choice[rows[t].values[j]];
            next &= rows[t+1].ok;
            const u8 extra=rows[t+1].ok & ~next;
            if (extra) {
                for (int j=0;j<4;++j)
                    if (active & (1<<j))
                        bad.terms.push_back({u8(rows[t].values[j]),extra});
            }
            if (!next) {
                required.push_back(std::move(bad));
                return;
            }
            active=next;
        }
        assert(false);
    }

    bool test(const Value& choice) {
        const auto before=required.size();
        int used=0;
        for (u8 x:choice) used|=x;
        for (int i:many) {
            const int a=offsets[i], b=offsets[i+1];
            int now=rows[a].ok & used;
            for (int t=a;t<b-1 && now;++t) {
                int next=0;
                for (int j=now;j;j&=j-1)
                    next|=choice[rows[t].values[__builtin_ctz(unsigned(j))]];
                now=next & rows[t+1].ok;
            }
            if (!now) learn(choice,used,i);
        }
        return required.size()==before;
    }

    bool satisfy(const u8* mapping,u8* labels) {
        std::array<u8,68> shifts{};
        Wide slot=0;
        for (int i=0;i<68;++i) {
            shifts[i]=4*mapping[i];
            slot|=Wide(1)<<shifts[i];
        }
        const Wide domain=slot*15;
        std::vector<Wide> clauses;
        clauses.reserve(required.size()+32);
        for (const auto& c:required)
            clauses.push_back(c.apply(shifts.data(),slot));
        while (const Wide assignment=solve(clauses,domain)) {
            Value values{};
            for (int i=0;i<68;++i)
                values[i]=(assignment>>shifts[i])&15;
            if (test(values)) {
                for (int i=0;i<68;++i) {
                    assert(weight(values[i])==1);
                    labels[i]=lowest(values[i]);
                }
                return true;
            }
            while (clauses.size()<required.size()) {
                const Wide c=required[clauses.size()].apply(shifts.data(),slot);
                assert(!(c&assignment));
                clauses.push_back(c);
            }
        }
        return false;
    }
};
} // namespace

extern "C" int gate_refit(int groups, int menus, const std::int32_t* offsets,
                          const i8* routes, int partitions, const u8* mappings, u8* labels) {
    if (groups<=0 || offsets[0]!=0 || offsets[groups]!=menus) return -2;
    for (int i=0;i<groups;++i) if (offsets[i]>=offsets[i+1]) return -2;
    for (int i=0;i<menus*4;++i) if (routes[i]>=68) return -2;
    Walk walk(offsets,groups,routes);
    if (!walk.possible) return -1;
    for (int k=0;k<partitions;++k) {
        const auto* part=mappings+68*k;
        for (int i=0;i<68;++i) if (part[i]>=32) return -2;
        if (walk.satisfy(part,labels)) return k;
    }
    return -1;
}
