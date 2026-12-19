// A reversible reading of a whole word after its first contact.
// Each chunk is the body, plus the input of an immediately following q if present.
// No displacement or fixed plaintext letter is assumed.

#include <algorithm>
#include <array>
#include <cstring>
#include <cstdint>
#include <set>
#include <vector>

namespace {
constexpr int N=17;
constexpr int idx38=2, idx40=5, after40=8;
struct Piece {
    int pos, w, tail, next;
};
struct Words {
    int size=0;
    Piece piece[3]{};
};
struct Reader {
    int n, cap, left, right;
    const uint8_t* src;
    const int *low, *high, *has_q;
    unsigned long long* counts;
    int *out;
    int *records;
    int limit;
    using Dictionary=std::array<int,3>;
    std::set<Dictionary> seen;
    int pos[N]{}, w[N]{}, label[N]{};
    int remaining[N]{};
    bool lengths[8][8][8]{};
    std::vector<int> previous;

    Dictionary id(const Words& d) const {
        Dictionary v{};
        for (int i=0;i<d.size;++i) {
            const auto& u=d.piece[i];
            for (int j=0;j<u.w-1;++j)
                v[i]=v[i]*18+src[u.pos+j]+1;
        }
        std::sort(v.begin(),v.end());
        return v;
    }

    bool recorded(const Words& d) const {
        return limit && d.size==cap && !seen.empty() && seen.count(id(d));
    }

    void init_sizes(const int* combos, int size) {
        for (int i=0;i<size;++i) {
            for (int m=0;m<8;++m) {
                int a=(m&1)?combos[3*i]+1:0;
                int b=(m&2)?combos[3*i+1]+1:0;
                int c=(m&4)?combos[3*i+2]+1:0;
                lengths[a][b][c]=lengths[a][c][b]=lengths[b][a][c]=true;
                lengths[b][c][a]=lengths[c][a][b]=lengths[c][b][a]=true;
            }
        }
        int last[17*17*17];
        std::fill_n(last,17*17*17,-1);
        previous.resize(n);
        for (int i=0;i+2<n;++i) {
            int code=src[i]*289+src[i+1]*17+src[i+2];
            previous[i]=last[code];
            last[code]=i;
        }
    }

    bool same(int i,int j,int size) const {
        return i>=1 && j>=1 && i+size<=n && j+size<=n && std::memcmp(src+i,src+j,size)==0;
    }

    int known(const Words& d,int p) const {
        for (int k=0;k<d.size;++k)
            if (src[d.piece[k].pos]==src[p]) return k;
        return -1;
    }

    template<class Next>
    bool at(int i,int p,const Words& dict,int predecessor,Next next) {
        if (p<1 || p+2>n || predecessor>=3 || dict.size>3) return false;
        int k=known(dict,p);
        int link=predecessor>=0 ? dict.piece[predecessor].next : -1;
        if (link>=0 && link!=k) return false;
        if (k>=0) {
            const Piece& v=dict.piece[k];
            if (p+v.w-1+has_q[i]>n || !same(p,v.pos,v.w-1)) return false;
            Words d=dict;
            if (has_q[i]) {
                int tail=src[p+v.w-1];
                if (v.tail>=0 && v.tail!=tail) return false;
                d.piece[k].tail=tail;
            }
            if (predecessor>=0) d.piece[predecessor].next=k;
            pos[i]=p; w[i]=v.w; label[i]=k;
            return next(d);
        }
        if (dict.size>=cap || dict.size>=3) return false;
        k=dict.size;
        for (int t=3;t<=7 && p+t-1+has_q[i]<=n;++t) {
            int widths[3]={dict.piece[0].w,dict.piece[1].w,dict.piece[2].w};
            widths[k]=t;
            if (!lengths[widths[0]][widths[1]][widths[2]]) continue;
            Words d=dict;
            ++d.size;
            d.piece[k]={p,t,has_q[i]?int(src[p+t-1]):-1,-1};
            if (predecessor>=0) d.piece[predecessor].next=k;
            pos[i]=p; w[i]=t; label[i]=k;
            if (next(d)) return true;
        }
        return false;
    }

    bool emit(const Words& dict) {
        if (limit) {
            const auto key=id(dict);
            if (seen.insert(key).second)
                std::copy(key.begin(),key.end(),records+3*(seen.size()-1));
            return int(seen.size())==limit;
        }
        for (int i=left;i<=right;++i) {
            out[3*i]=pos[i];
            out[3*i+1]=w[i]-1;
            out[3*i+2]=label[i];
        }
        out[3*N]=dict.size;
        return true;
    }

    bool before38(const Words& d) {
        if (left==idx38) return emit(d);
        if (recorded(d)) return false;
        const int stop=pos[idx38]-3-low[1];
        for (int p=std::max(1,pos[idx38]-7-high[1]);p<=stop;++p) {
            if (at(1,p,d,-1,[&](const Words& first){
                if (pos[idx38]-p-w[1]<low[1] || pos[idx38]-p-w[1]>high[1]) return false;
                for (int q=std::max(1,p-7-high[0]);q<=p-3-low[0];++q)
                    if (at(0,q,first,-1,[&](const Words& finish){
                        return p-q-w[0]>=low[0] && p-q-w[0]<=high[0] && emit(finish);
                    })) return true;
                return false;
            })) return true;
        }
        return false;
    }

    bool onwards(int i,const Words& d) {
        ++counts[i];
        if (recorded(d)) return false;
        if (i>right) return before38(d);
        const int j=i-1;
        const int prev=high[j]==0?label[j]:-1;
        const int begin=pos[j]+w[j];
        const int end=std::min(n-remaining[i],begin+high[j]);
        for (int p=begin+low[j];p<=end;++p) {
            if (at(i,p,d,prev,[&](const Words& after){return onwards(i+1,after);})) return true;
        }
        return false;
    }

    bool test38(int p,int x,const Words& d) {
        ++counts[3];
        return at(2,p,d,-1,[&](const Words& f){
            return at(3,p+w[2],f,label[2],[&](const Words& h){
                ++counts[4];
                for (int gap=low[3];gap<=high[3];++gap) {
                    int q=p+w[2]+w[3]+gap;
                    if (at(4,q,h,-1,[&](const Words& g){
                        int rem=x-q-w[4];
                        if (rem<low[4] || rem>high[4]) return false;
                        ++counts[5];
                        return onwards(after40,g);
                    })) return true;
                }
                return false;
            });
        });
    }

    bool run() {
        const int max_behind=3*7+high[3]+high[4];
        const int min_behind=3*3+low[3]+low[4];
        const int first=left==2?1:1+3+low[0]+3+low[1];
        remaining[right]=2+has_q[right];
        for (int i=right-1;i>=5;--i) remaining[i]=3+low[i]+remaining[i+1];
        for (int x=first+min_behind;x+remaining[5]<=n;++x) {
            for (int a=3;a<=7;++a) {
                if (!lengths[a][0][0]) continue;
                int y=x+a;
                if (y+6>n) continue;
                if (src[x]==src[y] && !same(x,y,a)) continue;
                for (int b=3;b<=7;++b) {
                    int z=y+b;
                    if (z+3>n) break;
                    int from=std::max(first,x-max_behind), end=x-min_behind;
                    Words d;
                    d.piece[0]={x,a,src[y-1],-1};
                    d.size=1;
                    if (src[x]==src[y]) {
                        if (a!=b || !same(x,z,a)) continue;
                    } else {
                        if (cap<2 || !lengths[a][b][0]) continue;
                        d.piece[1]={y,b,src[z-1],-1};
                        d.size=2;
                    }
                    int second=d.size-1;
                    d.piece[0].next=second;
                    int last=known(d,z);
                    pos[5]=x; pos[6]=y; pos[7]=z;
                    label[5]=0; label[6]=second;
                    w[5]=a; w[6]=b;
                    if (last>=0) {
                        int c=d.piece[last].w;
                        if (!same(z,d.piece[last].pos,c)) continue;
                        label[7]=last; w[7]=c;
                        d.piece[second].next=last;
                        ++counts[0];
                        for (int p=from;p<=end;++p)
                            if (test38(p,x,d)) return true;
                        continue;
                    }
                    if (cap<3) continue;
                    // Every first body on row 38 now has a known initial. Each
                    // includes a following q, so its first three letters recur.
                    if (previous[x]<from && previous[y]<from && previous[z]<from) continue;
                    ++counts[1];
                    label[7]=2; d.size=3; d.piece[second].next=2;
                    for (int v:{x,y,z}) {
                        for (int p=previous[v];p>=from;p=previous[p]) {
                            if (p>end) continue;
                            if (v==x && !same(p,x,a+b-1)) continue;
                            if (v==y && !same(p,y,b+2)) continue;
                            for (int c=3;c<=7 && z+c<=n;++c) {
                                if (!lengths[a][b][c]) continue;
                                if (v==z && !same(p,z,c)) continue;
                                if (v==y && !same(p,y,b+c-1)) continue;
                                w[7]=c;
                                d.piece[2]={z,c,src[z+c-1],-1};
                                ++counts[2];
                                if (test38(p,x,d)) return true;
                            }
                        }
                    }
                }
            }
        }
        return false;
    }
};
}

extern "C" int bodies(const uint8_t* data,int n,const int* lo,const int* hi,
                       const int* q,const int* combos,int size,int cap,int left,
                       int right,int* out,unsigned long long* counts,int* records,int limit) {
    if (n<0 || size<1 || cap<1 || cap>3 || (left!=0 && left!=2) || right<7 || right>16) return -1;
    Reader r{};
    r.src=data; r.n=n; r.cap=cap; r.left=left; r.right=right;
    r.low=lo; r.high=hi; r.has_q=q; r.out=out; r.counts=counts;
    r.records=records; r.limit=limit;
    r.init_sizes(combos,size);
    bool result=r.run();
    return limit?int(r.seen.size()):int(result);
}
