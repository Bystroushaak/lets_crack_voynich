#include <algorithm>
#include <array>
#include <cstdint>

namespace {
constexpr int N=272, fields=8;
constexpr unsigned Q=1u, O=2u, K=3u, T=4u, A=5u, R=6u;
constexpr unsigned QO=Q|(O<<3), QOK=QO|(K<<6), QOT=QO|(T<<6);
constexpr unsigned QOKAR=QOK|(A<<9)|(R<<12);
struct Counts {
    int vals[fields];
    unsigned front;
};
}

extern "C" void summarize(const unsigned char* text, int length, const unsigned* moves, int* dest) {
    std::array<Counts,N> left{},right{};
    auto* a=&left;
    auto* b=&right;
    for(int i=length-1;i>=0;--i) {
        const auto* row=moves+text[i]*N*4;
        for(int j=0;j<N;++j,row+=4) {
            Counts& out=(*b)[j];
            out=(*a)[row[0]];
            out.front=((out.front<<row[2])|row[1])&32767u;
            if(row[3]==0) continue;
            ++out.vals[row[3]-1];
            if(out.front<4096) continue;
            ++out.vals[3];
            if((out.front&63u)!=QO) continue;  // q o
            ++out.vals[4];
            if((out.front&511u)==QOK) {        // q o k
                ++out.vals[5];
                if(out.front==QOKAR) ++out.vals[7];  // q o k a r
            } else if((out.front&511u)==QOT) {  // q o t
                ++out.vals[6];
            }
        }
        std::swap(a,b);
    }
    for(int j=0;j<N;++j) std::copy_n((*a)[j].vals,fields,dest+j*fields);
}
