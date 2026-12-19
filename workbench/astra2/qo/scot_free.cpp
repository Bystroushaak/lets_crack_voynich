// One anchored q. A letter always advances the same number of slots mod 17.
// At each position a mask enumerates feasible slice lengths for a displacement.
#include <algorithm>
#include <array>
#include <cstdint>

namespace {
constexpr int N = 17;
constexpr int Q = 53 % N;
constexpr int Stride = 20;
constexpr int Width = 70;
constexpr int Size = 2 * Width + N + 5;
constexpr unsigned All = (1u << N) - 1;
using Mask = uint32_t;

struct Search {
    const Mask *board;
    const int *text;
    int right, back, first, limit, locked, mandatory;
    int *out;
    uint64_t *totals;
    uint64_t budget;
    int key[N]{};
    int used = 0;
    int forward[Width]{};
    int reverse[Width]{};
    int front = 0;
    int fields[3]{};
    int saved = 0;
    int full = 0;
    const int *target=nullptr;

    void record(int stage, int at, int amount) {
        ++totals[stage+1];
        const bool fixed = fields[0]==target[0] && fields[1]==target[1] && fields[2]==target[2];
        if (fixed) ++totals[stage+4];
        if (stage==2) ++full;
        if (saved==limit || (stage<2 && locked<2)) return;
        int *dest = out + Size*saved++;
        *dest++ = stage;
        *dest++ = at;
        *dest++ = front;
        *dest++ = amount;
        *dest++ = fixed;
        std::copy_n(key,N,dest);
        std::copy_n(forward,front,dest+N);
        std::copy_n(reverse,amount,dest+N+Width);
    }

    template<bool left>
    void extend(int j,int n,int pos) {
        if (++totals[0]>budget) return;
        if (left) {
            if (j==first) record(1,pos,n);
            if (j==back) {
                record(2,pos,n);
                return;
            }
        } else {
            if (j==right) {
                front=n;
                record(0,Q,0);
                extend<true>(0,0,Q);
                return;
            }
            if (j==7 || j==14 || j==21) {
                const int idx=j/7-1;
                if ((locked & 1) && n!=target[idx]) return;
                fields[idx]=n;
            }
            if ((locked & 1) && j<21) {
                const int remain=target[j/7]-n;
                if (remain<0 || remain>7 || !(target[3+j%7]&(1<<remain))) return;
            }
        }
        const int c = left ? text[-n] : text[n];
        const Mask *table = board + ((left?right:0)+j)*N*Stride + pos*Stride;
        const int known=key[c];
        Mask moves = known>=0 ? (1u<<known) : table[N]&~used;
        for (;moves && totals[0]<=budget;moves &= moves-1) {
            const int d=__builtin_ctz(moves);
            Mask sizes=table[d];
            if (!sizes) continue;
            const int to=left?(pos+N-d)%N:(pos+d)%N;
            if (mandatory) {
                const bool starts_q = left?j==0:(j==7 || j==14 || j==21 || j==26 || j==32 || j==43);
                if (starts_q != ((left?pos:to)==Q)) continue;
            }
            if (known<0) {
                key[c]=d;
                used |= 1u<<d;
            }
            while (sizes && totals[0]<=budget) {
                const int size=__builtin_ctz(sizes);
                sizes &= sizes-1;
                (left?reverse:forward)[n]=size;
                extend<left>(j+size,n+1,to);
            }
            if (known<0) {
                key[c]=-1;
                used ^= 1u<<d;
            }
        }
    }

    void run(){
        std::fill_n(key,N,-1);
        for (int i=1;i<=3 && totals[0]<=budget;++i) {
            forward[0]=i;
            extend<false>(i,1,Q);
        }
    }
};
}

extern "C" int scot(const uint32_t *table, const int *anchor, int right, int back, int first,
                    int limit, int locked, int mandatory, int *out, uint64_t *totals, uint64_t budget,
                    const int *target){
    if (right>=Width || back>=Width || right<=21 || back<=1 || first>=back || first<2 || limit<0) return -1;
    Search s{table,anchor,right,back,first,limit,locked,mandatory,out,totals,budget};
    s.target=target;
    s.run();
    if (totals[0]>budget) return -2;
    return s.saved;
}
