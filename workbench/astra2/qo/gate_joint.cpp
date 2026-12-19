// Extend the four-command walk to 68 independent variables and prescribed
// sets of starting residues. Use the same necessary pair implications.
#include "gate_refit.cpp"

namespace {
constexpr int every = (1 << 17) - 1;
using Rules = std::vector<std::vector<Edge>>;

std::vector<Edge> restrict_to(const Clause& clause, const u8* ids) {
    Value masks{};
    if (clause.anywhere) {
        for (int p=0; p<68; ++p) masks[ids[p]]=clause.anywhere;
    }
    for (Edge e:clause.terms) masks[ids[e.pos]]|=e.values;
    std::vector<Edge> active;
    for (u8 i=0;i<68;++i) {
        if (masks[i]==15) return {{0,15}};
        if (masks[i]) active.push_back({i,masks[i]});
    }
    return active;
}

bool choose(const Rules& rules, Value domain, Value& result) {
    while (true) {
        bool changed=false;
        int least=1000;
        Edge best{};
        for (const auto& terms:rules) {
            Edge first_term{};
            int size=0;
            bool satisfied=false;
            for (Edge e:terms) {
                u8 now=domain[e.pos];
                if (!(now & e.values)) continue;
                if (!(now & ~e.values)) {
                    satisfied=true;
                    break;
                }
                if (!size) first_term=e;
                ++size;
                if (size>=least) break;
            }
            if (satisfied) continue;
            if (!size) return false;
            if (size==1) {
                domain[first_term.pos]&=first_term.values;
                changed=true;
            } else if (size<least) {
                least=size;
                best=first_term;
            }
        }
        if (changed) continue;
        if (least==1000) {
            for (int j=0;j<68;++j) {
                assert(domain[j]>0);
                result[j]=domain[j]&-domain[j];
            }
            return true;
        }
        Value alternative=domain;
        alternative[best.pos]&=best.values;
        if (choose(rules,alternative,result)) return true;
        domain[best.pos]&=~best.values;
        assert(domain[best.pos]>0);
    }
}

struct Meter: Walk {
    const std::int32_t* starts;
    Meter(const std::int32_t* ix,int n,const i8* table,const std::int32_t* s)
        :Walk(ix,n,table),starts(s) {}

    // Learn the first possible crossing of a failed path. Only commands
    // present at a permitted initial position can start such a path.
    void missed(int i, int used, const Value& values) {
        int begin=offsets[i], end=offsets[i+1];
        Clause c;
        int extra=rows[begin].ok & ~used;
        if (extra) {
            if (starts[i]==every) c.anywhere=extra;
            else {
                for (u8 p=0;p<68;++p)
                    if (starts[i] & (1<<(p%17))) c.terms.push_back({p,u8(extra)});
            }
        }
        int active=rows[begin].ok & used;
        if (active) {
            for (int t=begin;t+1<end;++t) {
                int next=0;
                for (int j=0;j<4;++j)
                    if (active & (1<<j)) next|=values[rows[t].values[j]];
                next&=rows[t+1].ok;
                extra=rows[t+1].ok&~next;
                if (extra) {
                    for (int j=0;j<4;++j)
                        if (active & (1<<j)) c.terms.push_back({u8(rows[t].values[j]),u8(extra)});
                }
                active=next;
                if (!active) break;
            }
        }
        assert(!active);
        required.push_back(std::move(c));
    }

    bool inspect(const Value& values) {
        const auto n=required.size();
        int all=0;
        std::array<int,17> used{};
        for(int p=0;p<68;++p) {
            used[p%17]|=values[p];
            all|=values[p];
        }
        for (int i=0;i<count;++i) {
            int open=all;
            if (starts[i]!=every) {
                open=0;
                for (unsigned s=starts[i];s && open!=all;s&=s-1)
                    open|=used[__builtin_ctz(s)];
            }
            int a=offsets[i], b=offsets[i+1];
            int now=rows[a].ok & open;
            for (int t=a;t<b-1 && now;++t) {
                int next=0;
                for (unsigned v=now;v;v&=v-1)
                    next|=values[rows[t].values[__builtin_ctz(v)]];
                now=next & rows[t+1].ok;
            }
            if (!now) missed(i,open,values);
        }
        return required.size()==n;
    }

    bool fill(const u8* ids,u8* labels) {
        Value all{},chosen{};
        all.fill(15);
        Rules rules;
        rules.reserve(required.size()+32);
        for (;;) {
            while (rules.size()<required.size()) {
                auto r=restrict_to(required[rules.size()],ids);
                if (r.empty()) return false;
                rules.push_back(std::move(r));
            }
            if (!choose(rules,all,chosen)) return false;
            Value values{};
            for (int i=0;i<68;++i) values[i]=chosen[ids[i]];
            if (inspect(values)) {
                for (int i=0;i<68;++i) labels[i]=lowest(values[i]);
                return true;
            }
        }
    }
};
}

extern "C" int gate_joint(int n, int menus, const std::int32_t* ix, const i8* rows,
                          const std::int32_t* starts, int count, const u8* ids, u8* out) {
    if (n<=0 || ix[0]!=0 || ix[n]!=menus) return -2;
    for (int i=0;i<n;++i) if (ix[i]>=ix[i+1] || starts[i]<0 || starts[i]>every) return -2;
    for (int i=0;i<menus*4;++i) if (rows[i]>=68) return -2;
    Meter measure(ix,n,rows,starts);
    if (!measure.possible) return -1;
    for (int k=0;k<count;++k) {
        for (int t=0;t<68;++t) if (ids[t]>=68) return -2;
        if (measure.fill(ids,out)) return k;
        ids+=68;
    }
    return -1;
}
