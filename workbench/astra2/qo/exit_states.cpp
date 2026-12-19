// Independent occurrence search for a word with up to four fixed readings.
// Duplicated input initials and even duplicated strings may carry different states.
#include <cstdint>
#include <cstring>
#include <algorithm>
#include <array>
#include <vector>
#include <unordered_map>

namespace {
constexpr int N=17;
constexpr int Q=0, O=1, C=2;
constexpr int kind[N]={C,O,Q,C,Q,Q,Q,Q,O,Q,Q,Q,Q,Q,C,Q,C};
struct Route {
    int pos=0, size=0, target=-1, q=-1, chey=-1;
    unsigned seen_o=0,seen_ch=0;
};
struct Table {
    Route entry[4];
    int count=0;
};
using Signature=std::array<uint64_t,7>;
struct Hash {
    size_t operator()(const Signature& s) const {
        size_t total=0;
        for (auto v:s) total=(total^v)*1099511628211ULL;
        return total;
    }
};
struct Problem {
    const uint8_t* text;
    int n, policy, cap;
    const int *lo,*hi;
    bool separate;
    int *out;
    int capacity=1, filled=0;
    unsigned long long *groups=nullptr;
    std::unordered_map<Signature,int,Hash> seen;
    unsigned long long *visited;
    int pos[N]{}, choice[N]{}, before, after, earliest, need[N]{};
    bool width[7][7][7]{};

    void setup(const int* combos, int size) {
        for (int i=0;i<size;++i) {
            for (int mask=0;mask<8;++mask) {
                std::array<int,3> set{};
                for (int j=0;j<3;++j) if (mask>>j&1) set[j]=combos[3*i+j];
                std::sort(set.begin(),set.end());
                do {
                    width[set[0]][set[1]][set[2]]=true;
                } while (std::next_permutation(set.begin(),set.end()));
            }
        }
        earliest=1+6+lo[0]+lo[1];
        before=9+lo[3]+lo[4];
        after=21+hi[3]+hi[4];
        need[16]=2+(policy>0);
        for (int i=15;i>=5;--i) need[i]=3+lo[i]+need[i+1];
    }

    bool same(int i,int j,int size) const {
        return i>0 && j>0 && i+size<=n && j+size<=n && std::memcmp(text+i,text+j,size)==0;
    }

    bool accepts(const Table& tab,int size) const {
        if (cap==4) return true;
        if (tab.count==0) return width[size][0][0];
        if (tab.count==1) return width[tab.entry[0].size][size][0];
        return width[tab.entry[0].size][tab.entry[1].size][size];
    }

    bool assign(Route& r,int idx,int at) const {
        if (kind[idx]!=Q && !policy) return true;
        if (at+r.size>=n) return false;
        int letter=text[at+r.size];
        const unsigned bit=1u<<letter;
        if (kind[idx]==Q) {
            if (r.q>=0 && r.q!=letter) return false;
            if ((r.seen_o|r.seen_ch)&bit) return false;
            r.q=letter;
        } else {
            if (r.q==letter) return false;
            if (kind[idx]==O) {
                if (policy>=2 && (r.seen_ch&bit)) return false;
                r.seen_o|=bit;
            } else {
                if (policy>=2 && (r.seen_o&bit)) return false;
                r.seen_ch|=bit;
                if (policy>=3 && (idx==0 || idx==3)) {
                    if (r.chey>=0 && r.chey!=letter) return false;
                    r.chey=letter;
                }
            }
        }
        return true;
    }

    bool store(const Table& tab) {
        if (groups) {
            Signature sig{};
            for (int j=0;j<tab.count;++j) {
                const auto& r=tab.entry[j];
                for (int i=0;i<r.size;++i) sig[j]=sig[j]*18+text[r.pos+i]+1;
                sig[j]=sig[j]*18+r.q+1;
            }
            int j=4;
            for (int i:{0,3,8}) {
                const auto& r=tab.entry[choice[i]];
                sig[j]=choice[i]+1;
                for(int p=pos[i]+r.size;p<pos[i+1];++p) sig[j]=sig[j]*18+text[p]+1;
                ++j;
            }
            auto [it,added]=seen.emplace(sig,filled);
            ++groups[it->second];
            if (!added) return false;
        }
        int* record=out+3*N*filled;
        for (int i=0;i<N;++i) {
            record[3*i]=pos[i];
            record[3*i+1]=tab.entry[choice[i]].size;
            record[3*i+2]=choice[i];
        }
        return ++filled==capacity;
    }

    // Visit row 38, the suffix beyond row 40, then the two earlier tokens
    // in reverse order. Width ranges in both directions include both endpoints.
    bool search(int i,const Table& tab,int lock=-1,int anchor=-1) {
        ++visited[i];
        int prev=(i==3 || i==11 || i==16)?choice[i-1]:-1;
        if (prev>=0) lock=tab.entry[prev].target;
        int start=0,finish=n;
        if (i==2) {
            start=std::max(earliest,pos[5]-after);
            finish=pos[5]-before;
            if (anchor>=0) {
                if (anchor<start || anchor>finish) return false;
                start=finish=anchor;
            }
        } else if (i>=3) {
            const int j=i-1;
            const int right=pos[j]+tab.entry[choice[j]].size+1;
            start=right+lo[j];
            finish=std::min(n-2,right+hi[j]);
            if (i>=8) finish=std::min(finish,n-need[i]);
        }
        for (int k=0;k<4 && k<=tab.count && k<cap;++k) {
            if (lock>=0 && k!=lock) continue;
            const bool fresh=k==tab.count;
            int a=fresh?2:tab.entry[k].size;
            int b=fresh?6:a;
            for (int w=a;w<=b;++w) {
                if (fresh && !accepts(tab,w)) continue;
                int low=start,high=finish;
                if (i<=1) {
                    const int end=pos[i+1]-w-1;
                    low=std::max(1,end-hi[i]);
                    high=end-lo[i];
                } else if (i==4) {
                    low=std::max(low,pos[5]-w-1-hi[i]);
                    high=std::min(high,pos[5]-w-1-lo[i]);
                }
                high=std::min(high,n-w);
                for (int p=low;p<=high;++p) {
                    if (!fresh && (text[p]!=text[tab.entry[k].pos] || !same(p,tab.entry[k].pos,w))) continue;
                    if (fresh && separate) {
                        bool hit=false;
                        for (int m=0;m<k;++m) if (text[p]==text[tab.entry[m].pos]) hit=true;
                        if (hit) continue;
                    }
                    Table t=tab;
                    if (fresh) {
                        ++t.count;
                        t.entry[k].pos=p;
                        t.entry[k].size=w;
                    }
                    if (!assign(t.entry[k],i,p)) continue;
                    pos[i]=p; choice[i]=k;
                    if (prev>=0) t.entry[prev].target=k;
                    if (i==0) {
                        if (store(t)) return true;
                        continue;
                    }
                    int next=(i==4?8:i==16?1:i==1?0:i+1);
                    if (search(next,t)) return true;
                }
            }
        }
        return false;
    }

    // The four possible route sequences in the triple are AAA, ABA, ABB, ABC.
    // AAB is impossible because the exit of A is fixed.
    bool triple(int x,int a,int b,int c,int middle,int last,int anchor=-1,int lock=-1) {
        if (x<earliest+before || x+need[5]>n) return false;
        if (!width[a][middle?b:0][last==2?c:0]) return false;
        const int y=x+a+1, z=y+b+1;
        if (z+c+1+lo[7]+need[8]>n) return false;
        Table t;
        t.count=middle+1+(last==2);
        if (t.count>cap) return false;
        if (separate && middle && text[x]==text[y]) return false;
        if (separate && last==2 && (text[z]==text[x] || text[z]==text[y])) return false;
        t.entry[0]={x,a,middle,text[x+a]};
        if (middle) t.entry[1]={y,b,last,text[y+b]};
        if (last==2) t.entry[2]={z,c,-1,text[z+c]};
        if (!middle && !same(x,y,a+1)) return false;
        if (last!=2 && !same(last?y:x,z,c+1)) return false;
        pos[5]=x; pos[6]=y; pos[7]=z;
        choice[5]=0; choice[6]=middle; choice[7]=last;
        ++visited[17+t.count];
        return search(2,t,lock,anchor);
    }

    // Two equal starts in the triple itself.
    bool internal(int p,int r) {
        const int delta=r-p;
        if (delta<=7 && same(p,r,delta)) {
            const int s=delta-1;
            if (triple(p,s,s,s,0,0)) return true;
            if (cap>=2) for (int a=2;a<=6;++a)
                if (triple(p-a-1,a,s,s,1,1)) return true;
        }
        if (delta>=6 && cap>=2) {
            for (int a=2;a<=6;++a) {
                int b=delta-a-2;
                if (b>=2 && b<=6 && same(p,r,a+1) && triple(p,a,b,a,1,0)) return true;
            }
        }
        return false;
    }

    // All three routes differ. The first body of row 38, with its q input,
    // repeats in the triple. Its successor also repeats for the first two.
    bool external(int p,int r) {
        int d=r-p;
        if (d<=after && same(p,r,5)) {
            for (int a=2;a<=6;++a) for (int b=2;b<=6;++b) {
                if (!same(p,r,a+1+b)) continue;
                for (int c=2;c<=6;++c)
                    if (triple(r,a,b,c,1,2,p,0)) return true;
            }
        }
        if (d<=after+7 && d>=before+3 && same(p,r,5)) {
            for (int b=2;b<=6;++b) for (int c=2;c<=6;++c) {
                if (!same(p,r,b+1+c)) continue;
                for (int a=2;a<=6;++a)
                    if (triple(r-a-1,a,b,c,1,2,p,1)) return true;
            }
        }
        if (d>=before+6) {
            for (int c=2;c<=6 && same(p,r,c+1);++c) {
                int u=p+c+1;
                for (int b=2;b<=6;++b) {
                    int y=r-b-1;
                    bool others=same(u,y,2) || same(u,r,2);
                    for (int a=2;a<=6;++a) {
                        int x=y-a-1;
                        if (cap<4 && !others && !same(u,x,2)) continue;
                        if (triple(x,a,b,c,1,2,p,2)) return true;
                    }
                }
            }
        }
        return false;
    }

    // The first X of row 38 is the new route. Its last X is either
    // already in the triple (k<3), or that same new route (k==3).
    bool complete(int x,int a,int b,int c,int p,int first,int j,int middle,int e,int k) {
        int y=x+a+1,z=y+b+1;
        if (p<earliest || z+c+1+lo[7]+need[8]>n) return false;
        int m=p+first+1;
        int s=k==0?a:k==1?b:k==2?c:first;
        if (x-e-s-1<lo[4] || x-e-s-1>hi[4]) return false;
        if (e-m-middle-1<lo[3] || e-m-middle-1>hi[3]) return false;
        Table t;
        t.count=4;
        t.entry[0]={x,a,1,text[x+a]};
        t.entry[1]={y,b,2,text[y+b]};
        t.entry[2]={z,c,-1,text[z+c]};
        t.entry[3]={p,first,j,text[p+first]};
        if (t.entry[j].size!=middle || !same(m,t.entry[j].pos,middle)) return false;
        if (!same(e,t.entry[k].pos,s+1) || !assign(t.entry[j],3,m)) return false;
        pos[2]=p; pos[3]=m; pos[4]=e;
        pos[5]=x; pos[6]=y; pos[7]=z;
        choice[2]=3; choice[3]=j; choice[4]=k;
        choice[5]=0; choice[6]=1; choice[7]=2;
        return search(8,t);
    }

    bool previous_pair(int e,int k,int x,int a,int b,int c) {
        int y=x+a+1,z=y+b+1;
        if (z+c+1+lo[7]+need[8]>n || x<earliest+before) return false;
        int gap=x-e-(k==0?a:k==1?b:c)-1;
        if (gap<lo[4] || gap>hi[4]) return false;
        for (int j=0;j<3;++j) {
            int r=j==0?x:j==1?y:z;
            int w=j==0?a:j==1?b:c;
            for (int count=lo[3];count<=hi[3];++count) {
                int m=e-count-w-1;
                if (!same(m,r,w)) continue;
                for (int u=2;u<=6;++u)
                    if (complete(x,a,b,c,m-u-1,u,j,w,e,k)) return true;
            }
        }
        if (duplicated[e]) {
            for (int u=2;u<=6;++u) for (int count=lo[3];count<=hi[3];++count) {
                int m=e-count-u-1,p=m-u-1;
                if (same(p,m,u) && complete(x,a,b,c,p,u,3,u,e,k)) return true;
            }
        }
        return false;
    }

    std::vector<uint8_t> duplicated;

    // The third X on row 38 occurs again inside the triple.
    bool across(int e,int r) {
        if (e<earliest+6+lo[3] || r-e<3+lo[4] || r-e>7+hi[4]+14) return false;
        for (int w=2;w<=6 && same(e,r,w+1);++w) {
            int delta=r-e-w-1;
            for (int a=2;a<=6;++a) for (int b=2;b<=6;++b) {
                if (lo[4]<=delta && delta<=hi[4] && previous_pair(e,0,r,w,a,b)) return true;
                int gap=delta-a-1;
                if (lo[4]<=gap && gap<=hi[4] && previous_pair(e,1,r-a-1,a,w,b)) return true;
                gap-=b+1;
                if (lo[4]<=gap && gap<=hi[4] && previous_pair(e,2,r-a-b-2,a,b,w)) return true;
            }
        }
        return false;
    }

    // First and third X on row 38 share the fourth route. If the middle
    // route differs, its body occurs in the triple. Its last input may differ.
    bool local(int p,int e) {
        if (p<earliest || e-p<6+lo[3] || e-p>14+hi[3]) return false;
        for (int u=2;u<=6 && same(p,e,u+1);++u) {
            int m=p+u+1,first=e+u+1+lo[4],last=std::min(n-need[5],e+u+1+hi[4]);
            for (int gap=lo[3];gap<=hi[3];++gap) {
                int w=e-m-gap-1;
                if (w<2 || w>6) continue;
                if (w==u && same(p,m,u)) {
                    for (int x=first;x<=last;++x) for (int a=2;a<=6;++a)
                        for (int b=2;b<=6;++b) for (int c=2;c<=6;++c)
                            if (complete(x,a,b,c,p,u,3,w,e,3)) return true;
                }
                for (int r=first;r<=last+14;++r) {
                    if (!same(m,r,w)) continue;
                    for (int a=2;a<=6;++a) for (int b=2;b<=6;++b) {
                        if (complete(r,w,a,b,p,u,0,w,e,3)) return true;
                        if (complete(r-a-1,a,w,b,p,u,1,w,e,3)) return true;
                        if (complete(r-a-b-2,a,b,w,p,u,2,w,e,3)) return true;
                    }
                }
            }
        }
        return false;
    }

    bool find() {
        std::array<int,17*17*17> recent{};
        std::vector<int> previous(n);
        if (cap==4) {
            duplicated.resize(n);
            for (int i=earliest;i+5<n;++i) {
                if (text[i]==text[i+3] || (i+6<n && text[i]==text[i+4]) ||
                    (i+7<n && text[i]==text[i+5]) || (i+8<n && text[i]==text[i+6]) ||
                    (i+9<n && text[i]==text[i+7])) {
                    for (int u=2;u<=6;++u) if (same(i,i+u+1,u))
                        for (int d=lo[3];d<=hi[3] && i+2*u+2+d<n;++d) duplicated[i+2*u+2+d]=1;
                }
            }
        }
        for (int r=1;r+3<=n;++r) {
            const int index=289*text[r]+17*text[r+1]+text[r+2];
            int p=recent[index];
            previous[r]=p; recent[index]=r;
            for (;p>0 && r-p<=after+14;p=previous[p]) {
                int d=r-p;
                if (d>=3 && d<=14 && internal(p,r)) return true;
                if (cap>=3 && p>=earliest && d>=before && external(p,r)) return true;
                if (cap==4 && (across(p,r) || local(p,r))) return true;
            }
        }
        return false;
    }
};
}

extern "C" int run_routes(const uint8_t* src,int n,const int* low,const int* high,
        const int* width,int size,int separate,int cap,int policy,int* out,unsigned long long* visited,int capacity,
        unsigned long long* groups) {
    if (n<0 || cap<1 || cap>4 || (cap==4 && separate) || policy<0 || policy>3 || !size || capacity<=0) return -1;
    Problem p{};
    p.n=n; p.text=src; p.cap=cap; p.separate=separate; p.policy=policy;
    p.out=out; p.visited=visited;
    p.lo=low; p.hi=high; p.setup(width,size);
    if (groups && (high[0]>13 || high[3]>13 || high[8]>13)) return -1;
    p.capacity=capacity; p.groups=groups;
    p.find();
    return p.filled;
}
