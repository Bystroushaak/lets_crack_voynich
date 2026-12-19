// Necessary contact test on at most four body words and three gaps.
// A bit of choices denotes one complete segmentation of the current segment.
#include <cstdint>
#include <algorithm>
#include <array>

namespace {
constexpr int N=17;
constexpr int Q=53%17;
constexpr int BLOCK=14;
constexpr int STRIDE=BLOCK+4;
struct State {
    int delta[N];
    unsigned used;
};

struct Solver {
    int count,home;
    const uint64_t *paths;
    const uint32_t *moves;
    const int *data;
    int *out;
    int end[7]{};

    bool next(int row,int slot,int pos,uint64_t choices,State& key) {
        const int* w=data+row*STRIDE;
        if (slot==w[3]) end[row]=pos;
        if (slot==w[0]) {
            out[18+row]=__builtin_ctzll(choices);
            return begin(row+1,key);
        }
        const int c=w[slot+4];
        int which=(((w[1]*BLOCK+slot)*N+home)*N+pos);
        const uint64_t* options=paths+which*N;
        const int known=key.delta[c];
        if (known>=0) {
            uint64_t mask=choices&options[known];
            return mask && next(row,slot+1,(pos+known)%N,mask,key);
        }
        const unsigned saved=key.used;
        for (unsigned remain=moves[which]&~saved;remain;remain&=remain-1) {
            int d=__builtin_ctz(remain);
            uint64_t mask=choices&options[d];
            if (!mask) continue;
            key.delta[c]=d;
            key.used=saved|(1u<<d);
            if (next(row,slot+1,(pos+d)%N,mask,key)) return true;
        }
        key.delta[c]=-1;
        key.used=saved;
        return false;
    }

    bool begin(int row,State& key) {
        if (row==count) {
            out[0]=home+1;
            std::copy_n(key.delta,N,out+1);
            return true;
        }
        int z=data[row*STRIDE+2];
        return next(row,0,z<0?Q:end[z],~uint64_t(0),key);
    }

    bool solve() {
        for (home=0;home<N;++home) {
            State state{};
            std::fill_n(state.delta,N,-1);
            if (begin(0,state)) return true;
        }
        return false;
    }
};
}

extern "C" int steps_possible(const uint64_t* paths,const uint32_t* moves,int menus,
        const int* data,int count,int* result) {
    if (count<1 || count>7) return -1;
    for (int j=0;j<count;++j) {
        const int* w=data+j*STRIDE;
        if (w[0]<=0 || w[0]>BLOCK || w[1]<0 || w[1]>=menus || w[2]<-1 || w[2]>=j) return -1;
        if(w[3]<0 || w[3]>w[0]) return -1;
        for (int i=0;i<w[0];++i) if(w[i+4]<0 || w[i+4]>=N) return -1;
    }
    Solver s{};
    s.count=count;
    s.paths=paths; s.moves=moves; s.data=data; s.out=result;
    return int(s.solve());
}
