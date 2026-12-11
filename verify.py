"""Verify the fe70 signed tiling classification certificates using Python 3."""
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import json

TILE = [(x, 0) for x in range(7)] + [(x, 1) for x in (1, 2, 3)]
BASES = {"2x20", "2x30", "8x10", "10x10", "10x12", "10x14",
         "3x40", "5x16", "5x24", "8x15", "8x25"}


def orientations(tile):
    shapes = []
    for transpose in (False, True):
        for x_sign, y_sign in product((1, -1), repeat=2):
            cells = [(x_sign * (y if transpose else x),
                      y_sign * (x if transpose else y)) for x, y in tile]
            left = min(x for x, _ in cells)
            bottom = min(y for _, y in cells)
            shapes.append(tuple(sorted((x - left, y - bottom) for x, y in cells)))
    return shapes


def check_bases(shapes):
    records = json.loads(Path(__file__).with_name("certificates.json").read_text())
    assert BASES == set(records)
    for key, placements in records.items():
        width, height = map(int, key.split("x"))
        cover = [[0] * width for _ in range(height)]
        for orientation, start_x, start_y, coefficient in placements:
            assert type(coefficient) is int and coefficient != 0
            assert 0 <= orientation < 8
            for dx, dy in shapes[orientation]:
                x, y = start_x + dx, start_y + dy
                assert 0 <= x < width and 0 <= y < height
                cover[y][x] += coefficient
        assert all(val == 1 for row in cover for val in row), key
    print("Verified cellwise sums and confinement in all eleven base rectangles.")


def check_negative_certificates(shapes):
    column_weights = {8: [3, -2, 3, -3, 1, 0, 0, 0],
                      10: [3, 0, 3, -5, 3, 0, -2, 0, 3, 0]}
    for width, height in ((10, 2), (10, 4), (10, 6), (8, 5)):
        weights = column_weights[width]
        assert height * sum(weights) != 0
        for shape in shapes:
            if max(y for _, y in shape) >= height:
                continue
            for x0 in range(width - max(x for x, _ in shape)):
                assert sum(weights[x0 + x] for x, _ in shape) == 0
    print("Verified four separating colorings for confined copies.")


def determinant(rows):
    value = 0
    for perm in permutations(range(len(rows))):
        inversions = sum(v > w for j, v in enumerate(perm) for w in perm[j+1:])
        term = (-1) ** inversions
        for i, col in enumerate(perm):
            term *= rows[i][col]
        value += term
    return value


def check_lattice(shapes):
    vectors = set()
    for shape in shapes:
        for a, b in product(range(2), repeat=2):
            colors = [0] * 4
            for x, y in shape:
                colors[((x+a) % 2) + 2*((y+b) % 2)] += 1
            vectors.add(tuple(colors))
    assert len(vectors) == 8
    divisors = []
    for size in range(1, 5):
        common = 0
        for indices in combinations(range(4), size):
            for rows in combinations(sorted(vectors), size):
                minor = [[row[j] for j in indices] for row in rows]
                common = gcd(common, determinant(minor))
        divisors.append(common)
    assert divisors == [1, 1, 4, 80], divisors
    print("Smith invariant factors of the quotient are 1, 1, 4, 20.")


def check_quadrant(shapes):
    pair = list(shapes[0]) + [(x + 4, y) for x, y in shapes[3]]
    expected = {(x, 0) for x in range(10)} | {(x, 1) for x in range(1, 11)}
    assert len(set(pair)) == len(pair) == 20 and set(pair) == expected
    second = list(shapes[2]) + [(x + 6, y) for x, y in shapes[1]]
    targets = {(x, 0) for x in range(10)} | {(x, 1) for x in range(3, 13)}
    assert len(set(second)) == len(second) == 20 and set(second) == targets
    # Check the orientations and translation parameters on a finite patch.
    size = 64
    cover = [[0]*size for _ in range(size)]
    for k in range(0, size, 2):
        for m in range(0, size, 10):
            for dx, dy in pair:
                positions = ((k + m + dx, k + dy), (k + dy, k + 1 + m + dx))
                for x, y in positions:
                    if x < size and y < size:
                        cover[y][x] += 1
    assert all(val == 1 for row in cover for val in row)
    print("Verified the quadrant building block and the induced 64 by 64 patch.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O so assertions execute.")
    placements = orientations(TILE)
    assert len(set(placements)) == 8
    check_bases(placements)
    check_negative_certificates(placements)
    check_lattice(placements)
    check_quadrant(placements)
