// Circular order of q visits induced by the input, without any spelling table.
// Work on the 17 lists separately. One list corresponds to one starting phase.

#include <algorithm>
#include <cstdint>
#include <vector>

namespace {
constexpr int N = 17;

struct Trial {
    int width;
    int count;
    const int* offsets;
    const int* permit;
    int depth;
    long long* out;

    void record(int value, int field, int key, int phase, int from) {
        out[field] = value;
        out[field+1] = key;
        out[field+2] = phase;
        out[field+3] = from;
    }

    void ordered(const std::vector<uint8_t>& next, int key, int phase) {
        const int length = next.size();
        const int stop = length-width;
        out[8] += std::max(0, stop+1);
        for (int i=0; i<length; ++i) {
            uint32_t mask = 0;
            int k = 0;
            int colors = 0;
            const int upto = std::max(4, int(out[0]));
            for (; k<count && i+offsets[k]<length; ++k) {
                const uint32_t bit = 1u << next[i+offsets[k]];
                if (mask & bit) continue;
                mask |= bit;
                if (++colors == 4 && k > out[4]) record(k,4,key,phase,i);
                if (colors >= upto) break;
            }
            if (colors<=3 && k>out[4]) record(k,4,key,phase,i);
            if (i>stop || k<count) continue;
            if (colors < out[0]) record(colors,0,key,phase,i);
            if (colors<=3) ++out[9];
        }
    }

    void tally(const std::vector<uint8_t>& next, int key, int phase) {
        const int length = next.size();
        if (length<width) return;
        out[8] += length-width+1;
        int freq[N] = {};
        for (int i=0; i<width-1; ++i) ++freq[next[i]];
        for (int right=width-1; right<length; ++right) {
            ++freq[next[right]];
            int x=0, y=0, z=0;
            for (int v:freq) {
                if (v>z) {
                    z = v;
                    if (z>y) std::swap(y,z);
                    if (y>x) std::swap(x,y);
                }
            }
            const int i=right-width+1;
            if (x+y+z>out[0]) record(x+y+z,0,key,phase,i);
            --freq[next[i]];
        }
    }

    void edges(const std::vector<uint8_t>& letters, int key, int phase, int e) {
        const int length = letters.size();
        out[8] += std::max(0,length-width+1);
        for (int i=0; i<length; ++i) {
            int k=0;
            while (k<width && i+k<length && (permit[k] || letters[i+k]!=e)) ++k;
            if (k>out[0]) record(k,0,key,phase,i);
            if (k==width) ++out[9];
        }
    }
};
}

extern "C" int followers(const uint8_t* src, int n, const uint8_t* keys, int nkeys,
                          int e, const int* rules, int stride, int tasks, long long* results) {
    std::vector<Trial> suite;
    for (int j=0; j<tasks; ++j) {
        auto row=rules+j*stride;
        Trial t{row[0], row[1], row+3, row+3, row[2], results+10*j};
        if (t.depth==0 && (t.count<=0 || t.offsets[0]!=0 || t.offsets[t.count-1]>=t.width)) return -1;
        t.out[0]=t.depth==0 ? 18 : -1;
        t.out[4]=-1;
        suite.push_back(t);
    }
    std::vector<uint8_t> next[N], letters[N];
    for (int k=0; k<nkeys; ++k) {
        for (int p=0; p<N; ++p) {
            next[p].clear();
            letters[p].clear();
        }
        const auto* key=keys+k*N;
        int pos=0;
        for (int i=0; i<n; ++i) {
            pos+=key[src[i]];
            if (pos>=N) pos-=N;
            if (i<n-1) next[pos].push_back(src[i+1]);
            letters[pos].push_back(src[i]);
        }
        for (int p=0; p<N; ++p) {
            for (auto& trial:suite) {
                if (!trial.depth) trial.ordered(next[p],k,p);
                else if (trial.depth==1) trial.tally(next[p],k,p);
                else trial.edges(letters[p],k,p,e);
            }
        }
    }
    return 0;
}
