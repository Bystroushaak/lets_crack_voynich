// Extra displacement after q or on a visible space. Spaces themselves emit nothing.
#include <cstdint>
#include <vector>
#include <array>
#include <algorithm>
#include <utility>

namespace {

using Path=std::vector<int>;
using Arms=std::vector<Path>;
struct Angle {
    int first,space,goal,depth;
    int positions[17]{};
    int limit;
    int *solutions;
    std::array<std::vector<Arms>,17> test;
    std::uint64_t *totals;
    int *example;
    bool valid(int i) const {
        for (const auto& group:test[i]) {
            bool good=false;
            for (const auto& trail:group) {
                int angle=first;
                bool ok=true;
                for (int c:trail) {
                    const bool gap=c==17;
                    angle+=gap ? space : positions[c];
                    if (angle>16) angle-=17;
                    if (!angle && !gap) {
                        ok=false;
                        break;
                    }
                }
                if (ok) {good=true;break;}
            }
            if (!good) return false;
        }
        return true;
    }

    void search(int i,int used) {
        if (i<0 || i>=17 || i>=depth) return;
        const int stop=(i==0 && goal>=0)?goal+1:17;
        const int start=(i==0 && goal>=0)?goal:0;
        for (int v=start;v<stop;v++) {
            if ((used>>v)&1) continue;
            positions[i]=v;
            if (!valid(i)) continue;
            if (!totals[i]) std::copy_n(positions,i+1,example+depth*i);
            if (i+1==depth && totals[i]<static_cast<std::uint64_t>(limit))
                std::copy_n(positions,depth,solutions+depth*totals[i]);
            ++totals[i];
            if (i+1<depth) search(i+1,used|(1<<v));
        }
    }
};

} // namespace

extern "C" void change_home(int n,int depth,int first,int gap,int goal,const int *data,std::uint64_t *counts,int *saved,int limit,int *solutions) {
    if (depth<1 || depth>17 || first<0 || first>=17 || gap<0 || gap>=17) return;
    Angle visitor{};
    visitor.first=first;
    visitor.space=gap;
    visitor.depth=depth;
    visitor.goal=goal;
    visitor.totals=counts;
    visitor.example=saved;
    visitor.limit=limit;
    visitor.solutions=solutions;
    for (int i=0;i<n;++i) {
        int d=*data++,m=*data++;
        Arms own;
        for (int j=0;j<m;++j) {
            int k=*data++;
            own.emplace_back(data,data+k);
            data+=k;
        }
        visitor.test[d].push_back(std::move(own));
    }
    visitor.search(0,0);
}
