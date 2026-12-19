// The first five q arrivals force four closed sums. Group their
// physically possible displacements by equality pattern in the source.
#include <cstdint>
#include <vector>
#include <algorithm>
#include <unordered_map>

namespace {
constexpr int N=17;
constexpr int Q=53%N;
constexpr unsigned ALL=(1u<<N)-1;
constexpr int WIDTH=14;
constexpr int TAIL=7;
constexpr int ROW=TAIL+4;

uint64_t pattern(const uint8_t* v) {
    uint8_t seen[N]{};
    uint64_t value=0;
    for (int j=0;j<13;++j) {
        const int c=v[j];
        if (!seen[c]) seen[c]=j+1;
        value=(value<<4)+seen[c];
    }
    return value;
}

std::unordered_map<uint64_t,std::vector<int>> lookup;

struct Trial {
    const uint8_t *paths,*text;
    const unsigned *allow;
    unsigned long long *counts;
    int *out;
    int cap;
    int found=0;
    int start=0, id=0, h=0;
    unsigned used=0, before=0;
    int d[N]{}, trail[TAIL]{};
    bool first[6]{};

    void seen(int at, unsigned inside) {
        const unsigned under=1u<<((15-h+N)%N);
        const unsigned arrow=1u<<((Q-15+N)%N);
        first[at]=true;
        first[at+1]|=bool(inside&arrow);
        first[at+2]|=bool(inside&under);
        ++counts[6+at];
        counts[6+at+1]+=bool(inside&arrow);
        counts[6+at+2]+=bool(inside&under);
    }

    void right(int i,int outer,unsigned bits) {
        if (i==TAIL) {
            unsigned mask=d[text[0]]<0 ? ALL&~used : 1u<<d[text[0]];
            if (!mask) return;
            seen(3,mask);
            if (found<cap) {
                int* p=out+found*ROW;
                p[0]=start; p[1]=id; p[2]=bits; p[3]=mask;
                std::copy_n(trail,TAIL,p+4);
            }
            ++found;
            return;
        }
        const int c=text[WIDTH+i];
        const int old=d[c];
        const unsigned *menu=allow+((i*N+h-1)*N+outer)*N;
        unsigned available=old<0 ? ALL&~used : 1u<<old;
        for (;available;available&=available-1) {
            const int a=__builtin_ctz(available);
            unsigned choices=bits&menu[a];
            if (!choices) continue;
            trail[i]=a;
            d[c]=a;
            if (old<0) used|=1u<<a;
            right(i+1,(outer+a)%N,choices);
            if (old<0) used^=1u<<a;
            d[c]=old;
        }
    }

    void run(const uint8_t* data,int n) {
        for (start=0;start+WIDTH<=n;++start) {
            text=data+start;
            auto hit=lookup.find(pattern(text+1));
            if (hit==lookup.end()) continue;
            std::fill_n(first,6,false);
            for (int j:hit->second) {
                id=j;
                std::fill_n(d,N,-1);
                used=0;
                const uint8_t* path=paths+id*WIDTH;
                h=path[13];
                for(int w=0;w<13;++w) {
                    const int a=path[w];
                    d[text[w+1]]=a;
                    used|=1u<<a;
                }
                before=d[text[0]]<0 ? ALL&~used : 1u<<d[text[0]];
                seen(0,before);
                if (start+WIDTH+TAIL<=n) right(0,(Q+path[11]+path[12])%N,15);
            }
            for (int j=0;j<6;++j) counts[j]+=first[j];
        }
    }
};
}

extern "C" int prepare(const uint8_t* data,int n) {
    lookup.clear();
    for(int j=0;j<n;++j) {
        const uint8_t *path=data+j*WIDTH;
        for (int i=0;i<13;++i) if (path[i]>=N) return -1;
        if (!path[13] || path[13]>N) return -1;
        lookup[pattern(path)].push_back(j);
    }
    return int(lookup.size());
}

extern "C" int match_minimum(const uint8_t* paths,const uint8_t* text,int size,
        const unsigned* choices,unsigned long long* counts,int cap,int* out) {
    if (size<0 || cap<0 || lookup.empty()) return -1;
    for (int i=0;i<size;++i) if (text[i]>=N) return -1;
    Trial s{paths,nullptr,choices,counts,out,cap};
    s.run(text,size);
    return s.found;
}
