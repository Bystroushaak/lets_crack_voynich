// Each test is a sequence of up to four alternate readings of the same inscription.
// A zero prefix of ordinary shifts would have triggered the next q.
#include <cstdint>
#include <vector>
#include <array>
#include <algorithm>
#include <utility>

namespace {

using Counts = std::uint64_t;
using Sequence = std::vector<int>;
using Constraint = std::vector<Sequence>;

struct Search {
    std::array<int, 17> shifts{};
    std::array<std::vector<Constraint>, 17> checks;
    int width;
    bool normalize;
    Counts *totals;
    int *first;

    bool valid(int i) const {
        for (const auto& group: checks[i]) {
            bool passes=false;
            for (const auto& path: group) {
                int sum=0;
                bool ok=true;
                for (int j: path) {
                    sum+=shifts[j];
                    if (sum>=17) sum-=17;
                    if (!sum) {
                        ok=false;
                        break;
                    }
                }
                if (ok) {
                    passes=true;
                    break;
                }
            }
            if (!passes) return false;
        }
        return true;
    }

    void visit(int i, int taken) {
        if (i>=width) return;
        int limit=normalize && taken<=1 ? 2 : 17;
        for (int j=0;j<limit;j++) {
            if (taken&(1<<j)) continue;
            shifts[i]=j;
            if (!valid(i)) continue;
            if (!totals[i]) std::copy_n(shifts.begin(),i+1,first+17*i);
            ++totals[i];
            visit(i+1,taken|(1<<j));
        }
    }
};

} // namespace

extern "C" void enumerate_shifts(int n, int width, int normalized, const int *data, Counts *totals, int *first) {
    Search test{};
    test.width=width;
    test.normalize=normalized;
    test.totals=totals;
    test.first=first;
    for (int i=0;i<n;i++) {
        const int depth=*data++;
        const int options=*data++;
        Constraint group;
        for (int j=0;j<options;j++) {
            const int size=*data++;
            group.emplace_back(data,data+size);
            data+=size;
        }
        test.checks[depth].push_back(std::move(group));
    }
    test.visit(0,0);
}
