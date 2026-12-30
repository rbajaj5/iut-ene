import unittest
from fractions import Fraction
from itertools import product

from union_volume import UnionModel


def brute_union_qp(p, h, k):
    """List outputs in (Z/p^(k h²))^h with z=p, without counting fibers."""
    modulus = p**(k*h*h)
    rows = [range(0, modulus, p**(k*i*i)) for i in range(1, h+1)]
    images = set()
    for unit in range(1, modulus):
        if unit % p == 0:
            continue
        # t=p*unit. All matrices and all input lattice points are enumerated.
        column = [pow(unit, -k*(i*i-1), modulus) - p**(k*(i*i-1))
                  for i in range(2, h+1)]
        for x in product(*rows):
            images.add((x[0],) + tuple((a + x[0]*b) % modulus
                                       for a, b in zip(x[1:], column)))
    return Fraction(len(images), modulus**h)


class UnionVolumeTests(unittest.TestCase):
    def test_blind_full_quotients(self):
        for p, k in ((2, 1), (3, 1), (5, 1), (2, 2)):
            with self.subTest(p=p, k=k):
                model = UnionModel(p, 2, k)
                self.assertEqual(model.volume(), brute_union_qp(p, 2, k))
        self.assertEqual(UnionModel(5, 2).volume(), UnionModel(5, 2).upper)
        self.assertEqual(UnionModel(3, 2).volume(), Fraction(125, 6561))

    def test_shared_parameter_three_labels(self):
        # In z-normalized coordinates reduce modulo (256, 8, 256).
        # The last two input errors vanish in these quotients.
        images = {(a, a*pow(u, -3, 8) % 8, a*pow(u, -8, 256) % 256)
                  for u in range(1, 256, 2) for a in range(256)}
        model = UnionModel(2, 3)
        self.assertEqual(model.volume(), Fraction(len(images), 8*256*8*256))
        self.assertEqual(model.volume(), Fraction(83, 131072))
        self.assertEqual([model.count(s) for s in range(5)], [16, 8, 2, 1, 1])

    def test_dyadic_unramified_quadratic(self):
        # O/64 = (Z/64)[x]/(x²+x+1). Check all units for the sixth power.
        def mul(y, z):
            a, b = y
            c, d = z
            return ((a*c-b*d) % 64, (a*d+b*c-b*d) % 64)

        image = set()
        for x in product(range(64), repeat=2):
            if any(t % 2 for t in x):
                cube = mul(x, mul(x, x))
                image.add(mul(cube, cube))
        self.assertEqual(len(image), 128)
        self.assertEqual(UnionModel(2, 2, k=2, a=2).count(0), len(image))

    def test_29_and_ramification(self):
        model = UnionModel(29, 3)
        expected = [28*29**(7-s) if s < 3 else 7*29**(7-s) for s in range(8)]
        self.assertEqual([model.count(s) for s in range(9)], expected + [1])
        self.assertLess(model.volume(), Fraction(1, 29**6))
        # Over K/F of e=2, f=3 each consecutive pair has one F-precision.
        ext = UnionModel(29, 3, d=2, e=2, f=3)
        self.assertEqual([ext.count(s) for s in range(16)],
                         [c for c in expected for _ in range(2)])
        self.assertEqual(ext.box, Fraction(1, 29**18))
        self.assertEqual(ext.single, Fraction(1, 29**84))

    def test_uniform_bounds(self):
        for p, h, k in product((2, 3, 5, 11), range(1, 6), range(5)):
            model = UnionModel(p, h, k, d=2, e=2, f=2)
            actual = model.volume()
            self.assertLessEqual(model.single, model.lower)
            self.assertLessEqual(model.lower, actual)
            self.assertLessEqual(actual, model.upper)
            self.assertLessEqual(model.upper, model.single * model.q**model.M)
            self.assertLessEqual(model.single * model.q**model.M, model.box)

    def test_scope(self):
        wild = UnionModel(3, 2, base_e=2)
        self.assertLessEqual(wild.lower, wild.upper)
        with self.assertRaises(NotImplementedError):
            wild.volume()
        with self.assertRaises(ValueError):
            UnionModel(3, 2, d=1, e=2)
        with self.assertRaises(ValueError):
            UnionModel(4, 3)
        with self.assertRaises(ValueError):
            UnionModel(3, 3).count(-1)


if __name__ == "__main__":
    unittest.main()
