// Count every occurrence in the window, including the first q with a predecessor.
// One queue per residue covers all 17 initial positions at once.

#include <algorithm>
#include <cstdint>
#include <vector>

extern "C" int windows(const uint8_t* src, int n, const uint8_t* shifts, int e,
                       int cases, int width, int* results) {
    constexpr int N = 17;
    if (n <= width || width < 1 || cases < 1) return -1;
    std::vector<uint8_t> slots(N * width);
    for (int k = 0; k < cases; ++k) {
        const auto* key = shifts + k*N;
        if (key[e] != 1) return -1;
        int seen[N] = {}, edges[N] = {}, cursor[N] = {};
        int best = width+1, who = -1, ending = -1, offset = -1;
        int pos = key[src[0]];
        for (int j = 1; j < n; ++j) {
            const int d = src[j];
            pos += key[d];
            if (pos >= N) pos -= N;
            auto& at = cursor[pos];
            auto& old = slots[pos*width + at];
            if (seen[pos] >= width) edges[pos] -= old;
            old = (d == e);
            edges[pos] += old;
            ++seen[pos];
            if (++at == width) at = 0;
            if (seen[pos] >= width && edges[pos] < best) {
                best = edges[pos];
                who = pos;
                ending = j;
                offset = seen[pos] - width;
            }
        }
        results[4*k] = best;
        results[4*k+1] = who;
        results[4*k+2] = ending;
        results[4*k+3] = offset;
    }
    return 0;
}
