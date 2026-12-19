#include <algorithm>
#include <cstdint>

extern "C" void upper(const unsigned char* text, int length, const unsigned char* maps,
                      int size, int a, int g, int o, int* result) {
    for(int key=0;key<size;++key) {
        const auto* moves=maps+17*key;
        int pos=0;
        int counts[17][17]={};
        int next[17][17]={};
        int together[17]={};
        for(int i=0;i<length;++i) {
            const unsigned v=text[i];
            pos+=moves[v];
            if(pos>=17) pos-=17;
            ++counts[pos][v];
            if(i+1<length) {
                const int u=text[i+1];
                ++next[pos][u];
                together[pos]+=(int(v)==o || u==a || u==g);
            } else {
                together[pos]+=(int(v)==o);
            }
        }
        for(int p=0;p<17;++p) {
            int n=0,first=0,second=0,now=0;
            for(int j=0;j<17;++j) {
                n+=counts[p][j];
                now=std::max(now,counts[p][j]);
                const int n2=next[p][j];
                second=std::max(second,std::min(n2,first));
                first=std::max(first,n2);
            }
            auto* out=result+(key*17+p)*6;
            out[0]=n;
            out[1]=next[p][a]+next[p][g];
            out[2]=counts[p][o];
            out[3]=together[p];
            out[4]=first+second;
            out[5]=first+second+now;
        }
    }
}
