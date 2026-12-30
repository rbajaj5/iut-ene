"""Reproduce the worked examples. No files, network or dependencies required."""

from hulls import joint_index, normalized_degree, ring_hull, shear_hull
from spectra import hull_exponents, probe_exponents, witt_polynomial
from transport import phi, roots, slope
from witt import frobenius, ghosts, projector, star, teich


def show_examples():
    p, z, h = 3, 3, 3
    print("Unit-preserving lift at p = 3, z = 3, u = 2, n = 4")
    a = -phi(p, 2, z, 1, 4)[1]
    print("  lifted value", a, "   ordinary fourth power", (2*z)**4)
    print("  inverse-root slope", slope(p, roots(a, 4)))
    x = teich(z, 36)
    for u in (1, 4):
        y = frobenius(star(projector(p, 36, u), x), 4)
        print(f"  input orbit {u}, output at 1, 3, 9", *(ghosts(y)[i-1] for i in (1, 3, 9)))
    print("\nSplit model for the three labels of ell = 7")
    for label, exponents in [
        ("Identity", shear_hull(p, h, z, 0)),
        ("All ring symmetries", ring_hull(p, h, 1)),
        ("Shear by 3 and identity", shear_hull(p, h, z, 3)),
        ("Shear by 1 and identity", shear_hull(p, h, z, 1)),
    ]:
        print(f"  {label:27} {exponents}  mean log volume / log(3) = {-normalized_degree(exponents)}")
    dim, cost, repeats = joint_index(p, h, 2, 5)
    print(f"  distinct ghosts {dim}, repeats {repeats}, joint image size mod 3^5 = 3^{5*dim-cost}")
    print("\nTwo matrices with the same series, in a fixed splitting")
    for matrix in (((3, 0), (0, 81)), ((3, 0), (3, 81))):
        print(" ", matrix, "series", tuple(map(int, witt_polynomial(matrix))),
              "hull", hull_exponents(p, matrix), "probes", probe_exponents(p, matrix))


if __name__ == "__main__":
    show_examples()
