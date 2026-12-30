import unittest
from itertools import permutations, product

from hulls import (ghost_basis, in_ghost_lattice, joint_index, normalized_degree,
                       ring_hull, ring_orbits, shear, shear_hull)
from witt import ghosts, teich, from_ghosts


class SquareGhostTests(unittest.TestCase):
    def test_lattice_by_enumerating_witt_coordinates(self):
        # Integral lifts modulo p^A at indices 1, 4, 9. Other coordinates
        # cannot contribute except 2 and 3. This avoids using Dwork's lemma.
        for p, A in [(2, 2), (3, 1)]:
            modulus = p**A
            vectors = set()
            for a, b, c, d, e in product(range(modulus), repeat=5):
                vectors.add((a, (a**4+2*b**2+4*d) % modulus,
                             (a**9+3*c**3+9*e) % modulus))
            self.assertEqual(vectors, {x for x in product(range(modulus), repeat=3)
                                       if in_ghost_lattice(p, x)})
            dimension, cost, overlaps = joint_index(p, 3, 0, A)
            self.assertEqual(len(vectors), p**(A*dimension-cost))
            self.assertEqual(overlaps, 0)

    def test_all_small_ring_permutations(self):
        for p, h in [(2, 2), (2, 6), (3, 6), (5, 5), (7, 4)]:
            cols = ghost_basis(p, h)
            orbit = [set() for _ in range(h)]
            for perm in permutations(range(h)):
                if all(in_ghost_lattice(p, [col[i] for i in perm]) for col in cols):
                    for k, i in enumerate(perm):
                        orbit[k].add(i+1)
            self.assertEqual(set(map(frozenset, orbit)), set(map(frozenset, ring_orbits(p, h))))
            self.assertEqual(ring_hull(p, h, 2), tuple(2*min(s)**2 for s in orbit))

    def test_ring_boundary(self):
        for p in [2, 3, 5, 7, 17, 31]:
            for h in range(1, 83):
                self.assertEqual(ring_hull(p, h, 2) == (2,)*h, h <= 2 or p > h)
        self.assertEqual(ring_hull(3, 3, 1), (1, 4, 1))

    def test_shear_lifts_to_series(self):
        for q in [2, 3, 6, -5]:
            x = ghosts(teich(q, 36))
            moved = from_ghosts(t + x[0] - x[3] for t in x)
            self.assertTrue(all(t.denominator == 1 for t in moved))
            labels = [j*j-1 for j in range(1, 7)]
            self.assertEqual(tuple(ghosts(moved)[i] for i in labels),
                             shear(tuple(x[i] for i in labels)))

    def test_exact_loss(self):
        for p, h in [(2, 2), (2, 5), (3, 3), (3, 9), (5, 4), (7, 8)]:
            for col in ghost_basis(p, h):
                self.assertTrue(in_ghost_lattice(p, shear(col)))
                self.assertEqual(shear(shear(col), -1), col)
            for d in (1, 2):
                q = (p+1)*p**d
                for k in (0, 1, 5, 18):
                    expected = tuple(min(j*j*d, d+k) for j in range(1, h+1))
                    self.assertEqual(shear_hull(p, h, q, p**k), expected)
                self.assertEqual(normalized_degree(shear_hull(p, h, q)), d)
                self.assertEqual(shear_hull(p, h, q, 0), tuple(j*j*d for j in range(1, h+1)))

    def test_overlaps(self):
        self.assertEqual(joint_index(3, 3, 2, 5), (8, 13, 1))
        self.assertEqual(joint_index(3, 3, 2, 1), (8, 6, 1))
        self.assertEqual(joint_index(2, 4, 0), (4, 4, 0))

    def test_invalid_parameters(self):
        for args in [(1, 4, 2), (4, 5, 2), (3, 0, 1), (3, 3, 0)]:
            with self.assertRaises(ValueError):
                ring_hull(*args)
        with self.assertRaises(ValueError):
            shear_hull(3, 2, 2)
