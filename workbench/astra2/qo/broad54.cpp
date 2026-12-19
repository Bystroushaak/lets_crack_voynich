// Recognize the line backward at every possible end of a source excerpt.
// Treat a leading q stroke as a free letter. Each non-q mark always
// represents the same letter. Switches impose the stronger conditions.
#include <cstdint>
#include <algorithm>
#include <vector>

namespace {
constexpr int N=17;
constexpr int Symbols=64;
struct Step { int width, mark, outer; };
struct Query {
    int width;
    std::vector<Step> cuts[64];
    unsigned need[64]{};
    const uint8_t* src;
    int pos=0, stop=0, cap;
    int take[Symbols]{};
    int used=0;
    int outer, injective, all;
    uint64_t *paths, *totals;
    uint8_t *status;
    uint64_t *sample;
    int saved=0;

    template<bool unique,bool inside,bool every>
    bool walk(int remaining,int index,int start,uint64_t path) {
        if (!remaining) {
            ++totals[0];
            status[start]=1;
            if (saved<cap) {
                sample[saved*3]=start;
                sample[saved*3+1]=index;
                sample[saved*3+2]=path;
                ++saved;
            }
            return true;
        }
        if (index<int(need[remaining])) return false;
        int letter=src[index-1], flag=1<<letter;
        bool yes=false;
        for (auto step:cuts[remaining]) {
            if (inside && step.outer) continue;
            bool known=step.mark<0 || take[step.mark]>=0;
            if (step.mark>=0) {
                if (known && take[step.mark]!=letter) continue;
                if (unique && !known && (used&flag)) continue;
                if (!known) {
                    take[step.mark]=letter;
                    if (unique) used |= flag;
                }
            }
            int next=remaining-step.width;
            bool hit=walk<unique,inside,every>(next,index-1,start,path|(1ULL<<next));
            if (!known) {
                take[step.mark]=-1;
                if (unique) used ^= flag;
            }
            if (hit && !every) return true;
            yes|=hit;
        }
        return yes;
    }

    template<bool unique,bool inside,bool every> void run() {
        std::fill_n(take,Symbols,-1);
        for (int end=pos;end<stop;++end) {
            if (walk<unique,inside,every>(width,end+1,end,0)) {
                ++totals[1];
            }
        }
    }

    void evaluate() {
        if (injective && outer && all) return run<true,false,true>();
        if (injective && !outer && all) return run<true,true,true>();
        if (injective && outer) return run<true,false,false>();
        if (injective) return run<true,true,false>();
        if (outer) return run<false,false,false>();
        return run<false,true,false>();
    }
};
}

extern "C" int backward(const uint8_t* src,int n,const int* table,int count,int width,
        int outer,int injective,int all,uint8_t* status,uint64_t* totals,
        int cap,uint64_t* sample) {
    if (n<0 || width<=0 || width>63 || cap<0 || (all && !injective)) return -1;
    Query t{};
    t.src=src; t.width=width; t.stop=n;
    t.outer=outer; t.injective=injective; t.all=all;
    t.status=status; t.totals=totals; t.sample=sample; t.cap=cap;
    for (int i=0;i<n;++i) if (src[i]>=N) return -1;
    for (int i=0;i<count;++i) {
        int end=table[i*4],length=table[i*4+1],symbol=table[i*4+2];
        if (end<1 || end>width || length<1 || length>end || symbol<-1 || symbol>=Symbols) return -1;
        t.cuts[end].push_back({length,symbol,table[i*4+3]});
    }
    for (int i=1;i<=width;++i) {
        t.need[i]=1000;
        for (auto step:t.cuts[i]) {
            if (outer || !step.outer) t.need[i]=std::min(t.need[i],1+t.need[i-step.width]);
        }
    }
    t.evaluate();
    return t.saved;
}
