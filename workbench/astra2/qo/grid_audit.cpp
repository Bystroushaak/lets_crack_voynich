// Independent domain solver. A position is a zero-based outer residue.
// Each edge joins a start, a plaintext letter and an end. The contact table
// comes directly from a full VM turn, indexed by home, start and letter.
#include <cstdint>
#include <algorithm>
#include <array>

namespace {
constexpr int N = 17;
constexpr int MAX_EDGES = 4*7+3*14;
constexpr unsigned ALL = (1u<<N)-1;
constexpr int ORIGIN = 0;
constexpr int Q = 52%N;
using Set = unsigned;
struct Edge {
    int a, c, b, slot, group;
};
struct Values {
    Set letters[N];
    Set positions[MAX_EDGES+1];
};
inline Set rotate(Set mask,int d) {
    return ((mask<<d) | (mask>>(N-d))) & ALL;
}
struct Checker {
    int n, home, slots;
    const Edge* edges;
    const uint64_t* choices;
    const Set* possible;
    Set used;
    uint64_t visits;
    bool exact;

    int address(const Edge& w,int s) const {
        return (home*slots+w.slot)*N + s;
    }

    bool check_segmentation(const Values& v) const {
        if (!exact) return true;
        uint64_t left[7];
        std::fill_n(left,7,~uint64_t(0));
        for (int i=0;i<n;++i) {
            const Edge& w=edges[i];
            int pos=__builtin_ctz(v.positions[w.a]);
            int d=__builtin_ctz(v.letters[w.c]);
            left[w.group]&=choices[address(w,pos)*N+d];
            if (!left[w.group]) return false;
        }
        return true;
    }

    bool search(Values v) {
        ++visits;
        bool changed;
        do {
            changed=false;
            Set taken=0;
            for (Set letters=used;letters;letters&=letters-1) {
                Set k=v.letters[__builtin_ctz(letters)];
                if (!(k&(k-1))) {
                    if (taken&k) return false;
                    taken|=k;
                }
            }
            for (Set letters=used;letters;letters&=letters-1) {
                Set& k=v.letters[__builtin_ctz(letters)];
                if (k&(k-1)) {
                    changed|=!!(k&taken);
                    k&=~taken;
                    if (!k) return false;
                }
            }
            // Supports for the three variables on each edge. Sweep backwards
            // from known endpoints, unlike the path enumeration.
            for (int i=n-1;i>=0;--i) {
                const Edge& w=edges[i];
                Set &a=v.positions[w.a],&c=v.letters[w.c],&b=v.positions[w.b];
                Set aa=0,cc=0,bb=0;
                for (Set where=a;where;where&=where-1) {
                    int s=__builtin_ctz(where);
                    Set valid=possible[address(w,s)] & c & rotate(b,N-s);
                    if (valid) {
                        aa|=1u<<s;
                        cc|=valid;
                        bb|=rotate(valid,s);
                    }
                }
                if (!cc) return false;
                changed|=(a!=aa || c!=cc || b!=bb);
                a=aa; c=cc; b=bb;
            }
        } while (changed);
        int smallest=N+1, letter=-1;
        for (Set m=used;m;m&=m-1) {
            int k=__builtin_ctz(m), size=__builtin_popcount(v.letters[k]);
            if (size>1 && size<smallest) {
                smallest=size;
                letter=k;
            }
        }
        // Known letters determine every position from the q boundary.
        if (letter<0) return check_segmentation(v);
        for (Set options=v.letters[letter];options;options&=options-1) {
            v.letters[letter]=options&-options;
            if (search(v)) return true;
        }
        return false;
    }
};
}
extern "C" int check_graph(int n,const int* data,int slots,const uint64_t* choices,
                           const Set* possible,int exact,uint64_t* visits) {
    if (n<1 || n>MAX_EDGES) return -1;
    Checker f{};
    Edge edges[MAX_EDGES];
    f.n=n;
    f.slots=slots;
    f.choices=choices;
    f.possible=possible;
    f.exact=exact;
    f.edges=edges;
    for (int i=0;i<n;++i) {
        const int* p=data+i*5;
        Edge w{p[0],p[1],p[2],p[3],p[4]};
        if (w.a<0 || w.a>n || w.b<0 || w.b>n || w.c<0 || w.c>=N || w.slot<0 || w.slot>=slots ||
            w.group<0 || w.group>=7 || w.a==w.b) return -1;
        edges[i]=w;
        f.used|=1u<<w.c;
    }
    Values v{};
    std::fill_n(v.letters,N,ALL);
    std::fill_n(v.positions,n+1,ALL);
    v.positions[ORIGIN]=1u<<Q;
    for (int h=N-1;h>=0;--h) {
        f.home=h;
        if (f.search(v)) {
            *visits=f.visits;
            return 1+h;
        }
    }
    *visits=f.visits;
    return 0;
}
