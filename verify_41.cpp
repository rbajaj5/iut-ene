// Independent check by reduced Weierstrass coefficients at X=96.
// c++ -std=c++17 -O2 verify_41.cpp -o /tmp/verify_41 && /tmp/verify_41
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>

using I = long long;
using Row = std::array<I, 10>;

int main() {
    constexpr I X = 96, A = X*X, B = X*X*X, Mmax = X*X*X*X*X*X/864;
    std::vector<I> powers;
    for (I k = 2; k*k*k*k*k*k*k <= Mmax; ++k)
        powers.push_back(k*k*k*k*k*k*k); // Composite k are harmless.
    std::vector<Row> rows;
    I models = 0, positive = 0;
    for (I a1 : {0,1}) for (I a2 : {-1,0,1}) for (I a3 : {0,1}) {
        const I b2 = a1*a1 + 4*a2;
        // |48 a4| <= A + b2^2 + 24 |a1 a3|.
        const I L = (A + b2*b2 + 24*a1*a3)/48;
        for (I a4 = -L; a4 <= L; ++a4) {
            const I b4 = a1*a3 + 2*a4, c4 = b2*b2 - 24*b4;
            if (std::abs(c4) > A) continue;
            const I base = -b2*b2*b2 + 36*b2*b4 - 216*a3*a3;
            const I H = (B + std::abs(base))/864; // c6 = base - 864 a6.
            for (I a6 = -H; a6 <= H; ++a6) {
                const I c6 = base - 864*a6;
                if (std::abs(c6) > B) continue;
                const I b6 = a3*a3 + 4*a6;
                const I b8 = b2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4;
                const I delta = -b2*b2*b8 - 8*b4*b4*b4 - 27*b6*b6 + 9*b2*b4*b6;
                if (c4*c4*c4 - c6*c6 != 1728*delta) return 1;
                if (!delta || std::gcd(c4, delta) != 1) continue;
                ++models;
                I rest = std::abs(delta);
                if (std::none_of(powers.begin(), powers.end(),
                                 [rest](I v){return rest % v == 0;})) continue;
                ++positive;
                I N = 1, Y6 = 1;
                for (I p = 2; p*p <= rest; ++p) {
                    if (rest % p) continue;
                    N *= p;
                    I exponent = 0;
                    while (rest % p == 0) {
                        rest /= p;
                        if (++exponent > 6) Y6 *= p;
                    }
                }
                N *= rest;
                if (Y6 > N) rows.push_back({c4,c6,delta,N,Y6,a1,a2,a3,a4,a6});
            }
        }
    }
    std::sort(rows.begin(), rows.end(), [](const Row& l, const Row& r) {
        return std::tie(l[3],l[0],l[1]) < std::tie(r[3],r[0],r[1]);
    });
    std::cout << "c4,c6,delta,N,Y6,a1,a2,a3,a4,a6\n";
    for (const Row& row : rows) {
        bool comma = false;
        for (I v : row) {
            if (comma) std::cout << ',';
            std::cout << v;
            comma = true;
        }
        std::cout << '\n';
    }
    return (models == 5735935 && positive == 31844 && rows.size() == 41) ? 0 : 2;
}
