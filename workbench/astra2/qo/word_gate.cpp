// The first word contributes a choice of initial angles. Later words forbid angles.
#include <cstdint>
#include <vector>
#include <array>
#include <algorithm>

namespace {

using u8 = std::uint8_t;
using u16 = std::uint16_t;
using u32 = std::uint32_t;
using Counts = std::array<u16, 3>;
constexpr u32 FULL = (1u << 17) - 1;

struct Passage {
    int cuts;
    u8 first;
    u8 n;
    u8 after[12];
};

struct Arms {
    u32 short_q, qo, any;
};

int load(Passage *dest, const u8 *rows, int n, int size, const u8 *delta) {
    for(int i=0; i<n; ++i) {
        Passage &r=dest[i];
        const u8 *row=rows+i*size;
        r.cuts=row[0];
        r.n=0;
        int angle=0;
        for(int j=1; j<size && row[j]!=255; ++j) {
            if(row[j]>=34) return 1;
            if(row[j]>=17 && r.n==0) r.first=angle%17;
            angle+=delta[row[j]%17];
            if(row[j]>=17) {
                if(r.n==12) return 2;
                r.after[r.n++]=angle%17;
            }
        }
        if(!r.n || r.cuts<1 || r.cuts>4) return 3;
    }
    return 0;
}

// A fresh q removes the effect of prior letters. For a longer cut subtract
// the ordinary steps of o, k or ar that the exceptional stroke swallowed.
std::array<int,4> lengths(const u8 *s) {
    const int o=s[8], ok=o+s[5];
    return {0,o,ok%17,(ok+s[0]+s[9])%17};
}

Arms openings(const Passage &r,const std::array<int,4>& added) {
    const auto bit=[&](int i) {return 1u<<((added[i]+17-r.first)%17);};
    const u32 q=bit(0),qo=r.cuts>=2?bit(1):0;
    u32 v=q|qo;
    for(int i=2;i<r.cuts;++i) v|=bit(i);
    return {q,qo,v};
}

u32 tail(const Passage &r) {
    u32 result=0;
    for(int j=0;j<r.n;++j) result|=1u<<((r.after[j]+17-r.first)%17);
    return result;
}

void count(Counts &c, const Arms &a, u32 b) {
    c[0]+=bool(a.short_q&b);
    c[1]+=bool(a.qo&b);
    c[2]+=((a.any&b)==a.any);
}

u32 rotate(u32 mask,int amount) {
    return ((mask >> amount)|(mask << (17-amount))) & FULL;
}

} // namespace

extern "C" int gate_counts(int keys, int n, int width, int split, int draws, const u8 *delta,
                            const u8 *data, const u16 *deals, u16 *out) {
    std::vector<Passage> rows(n);
    std::vector<Arms> start(n);
    std::vector<u32> rest(n);
    for(int key=0;key<keys;++key) {
        const u8 *s=delta+key*17;
        const int error=load(rows.data(),data,n,width,s);
        if(error) return error;
        const auto added=lengths(s);
        for(int i=0;i<n;++i) {
            rest[i]=tail(rows[i]);
            start[i]=openings(rows[i],added);
        }
        for(int d=0;d<draws;++d) {
            const u16 *order=deals+d*n;
            Counts a{},b{};
            for(int i=0;i<split;++i) count(a,start[i],rest[order[i]]);
            for(int i=split;i<n;++i) count(b,start[i],rest[order[i]]);
            std::copy(a.begin(),a.end(),out);
            std::copy(b.begin(),b.end(),out+3);
            out+=6;
        }
    }
    return 0;
}

// For each key and each constant turn on spaces, return the set of allowable
// post-q offsets, one bit per value of B-H. Keep an independent cut per occurrence.
extern "C" int gate_changes(int keys,int n,int width,int gaps,const u8 *delta,const u8 *data,u32 *out) {
    std::vector<Passage> rows(n);
    for(int key=0;key<keys;++key) {
        const u8 *s=delta+key*17;
        const int error=load(rows.data(),data,n,width,s);
        if(error) return error;
        const auto added=lengths(s);
        for(int g=0;g<gaps;++g) {
            u32 q=FULL,qo=FULL,free=FULL;
            for(int i=0;i<n && (q|qo|free);++i) {
                const auto &r=rows[i];
                u32 b=0;
                for(int j=0;j<r.n;++j) b|=1u<<((r.after[j]+(j+1)*g)%17);
                q&=~b;
                if(r.cuts>1) qo&=~rotate(b,added[1]);
                if(!free) continue;
                u32 all=b;
                for(int k=1;k<r.cuts && all;++k) all&=rotate(b,added[k]);
                free&=~all;
            }
            *out++=q;
            *out++=qo;
            *out++=free;
        }
    }
    return 0;
}
