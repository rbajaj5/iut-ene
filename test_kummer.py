import unittest

from hulls import shear
from kummer import all_powers_hull, kummer_hull, tame_characters


class KummerTests(unittest.TestCase):
    def test_tame_29(self):
        # The powers of 4 give all roots. The derivative is a unit at each.
        roots = {pow(4, k, 29) for k in range(14)}
        self.assertEqual(len(roots), 14)
        self.assertEqual(roots, {x for x in range(29) if pow(x, 14, 29) == 1})
        self.assertTrue(all(14 * pow(x, 13, 29) % 29 for x in roots))
        weights = tame_characters(29, 3, 14, 4)
        self.assertEqual(weights, (1, 5, 7))
        self.assertEqual(kummer_hull(3, 14, 1), (1, 4, 9))

        def action(x):
            return tuple(a*b % 29 for a, b in zip(weights, x))

        e1 = (1, 0, 0)
        self.assertEqual(action(shear(e1)), (2, 5, 7))
        self.assertEqual(shear(action(e1)), (2, 1, 1))

    def test_independent_cyclic_weight_search(self):
        # Test each possible leading term z^t in a matrix entry for z^14=29.
        # Equivariance requires g_ij * weight_j = weight_i * sigma(g_ij).
        p, m, h = 29, 14, 13
        for root in (4, 5, 6, 9, 13, 22):
            w = tame_characters(p, h, m, root)
            rows = tuple(
                min(t+j*j for j, wj in enumerate(w, 1) for t in range(m)
                    if (wj - wi * pow(root, t, p)) % p == 0)
                for wi in w
            )
            self.assertEqual(rows, kummer_hull(h, m, 1))
            fixed_rows = tuple(min(j*j for j, wj in enumerate(w, 1) if wi == wj)
                               for wi in w)
            self.assertEqual(fixed_rows, all_powers_hull(h, m, 1))

    def test_coverage_and_sharp_transvections(self):
        for h in range(1, 9):
            for e in range(1, 18):
                for d in (1, 2, 3, 6, 14):
                    rows = kummer_hull(h, e, d)
                    self.assertEqual(rows == (d,)*h,
                                     h == 1 or (h == 2 and 3*d % e == 0) or d % e == 0)
                    for i, r in enumerate(rows, 1):
                        # Search for the smallest integral valuation in z^(i^2-1)F.
                        cost = (i*i - 1)*d
                        while cost >= e:
                            cost -= e
                        self.assertEqual(r, d + cost)
                    fixed = all_powers_hull(h, e, d)
                    self.assertEqual(fixed == (d,)*h, h == 1 or
                                     (h == 2 and 3 % e == 0) or e == 1)

    def test_unramified_distinction(self):
        self.assertEqual(pow(2, 14, 29), 28)  # 2 is nonsquare mod 29.
        self.assertEqual(kummer_hull(3, 1, 1), (1, 1, 1))
        self.assertEqual(all_powers_hull(3, 2, 1), (1, 4, 1))

    def test_bad_inputs(self):
        for p, m, root in [(29, 14, 1), (29, 14, 2), (28, 1, 1), (29, 9, 1)]:
            with self.assertRaises(ValueError):
                tame_characters(p, 3, m, root)
        for fun in (kummer_hull, all_powers_hull):
            with self.assertRaises(ValueError):
                fun(3, 0, 1)


if __name__ == "__main__":
    unittest.main()
