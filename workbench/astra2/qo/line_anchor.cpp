// Restrict the paragraph search to the literal .40 returns of a complete line.
#include "exit_states.cpp"

extern "C" int anchored(const uint8_t* src, int n, const int* low, const int* high,
        const int* menu, int count, const int* seed, int* out,
        unsigned long long* groups, int capacity) {
    if (n<0 || !count || capacity<=0 || !groups || high[0]>13 || high[3]>13 || high[8]>13) return -1;
    unsigned long long visits[21]{};
    Problem p{};
    p.n=n; p.text=src; p.cap=4; p.policy=3;
    p.out=out; p.visited=visits;
    p.lo=low; p.hi=high; p.setup(menu,count);
    p.capacity=capacity; p.groups=groups;
    const int x=seed[0], a=seed[1], b=seed[2], c=seed[3], j=seed[4], k=seed[5];
    if (x<=0 || x>n || a<2 || a>6 || b<2 || b>6 || c<2 || c>6) return -1;
    if (j<0 || j>1 || k<0 || k>j+1 || (!j && (k!=0 || a!=b)) ||
            (k==0 && a!=c) || (k==1 && b!=c)) return -1;
    p.triple(x,a,b,c,j,k);
    return p.filled;
}
