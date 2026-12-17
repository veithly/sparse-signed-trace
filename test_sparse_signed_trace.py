import itertools
import random
import unittest

from sparse_signed_trace import compare


def literal(word, edge):
    traces = []
    for x, y in ((1, 0), (0, 1)):
        for b in word:
            x, y = (edge + b) * x - y, x
        traces.append((x, y))
    return traces[0][0] + traces[1][1]


def coefficient_sums(length, marks):
    weights = [2, 0]
    for count in range(1, len(marks) + 1):
        for subset in itertools.combinations(marks, count):
            product = length + subset[0] - subset[-1]
            for a, b in zip(subset, subset[1:]):
                product *= b - a
            weights[count % 2] += product
    return tuple(weights)


class TraceTests(unittest.TestCase):
    def test_exhaustive_direct(self):
        for length in range(12):
            for word in itertools.product((0, 1), repeat=length):
                marks = [i for i, mark in enumerate(word) if mark]
                result = compare(length, iter(marks))
                self.assertEqual(result.positive_edge, literal(word, 2))
                self.assertEqual(result.negative_edge, literal(word, -2))
                self.assertGreaterEqual(result.difference, 0)
                if marks:
                    self.assertGreaterEqual(result.difference, 2 ** len(marks))

    def test_cyclic_coefficient_reference(self):
        rng = random.Random(11312)
        for _ in range(900):
            length = rng.randint(1, 200000)
            marks = sorted(rng.sample(range(length), rng.randrange(min(length, 9) + 1)))
            result = compare(length, marks)
            self.assertEqual((result.even_weight, result.odd_weight),
                             coefficient_sums(length, marks))

    def test_sparse_huge_odd(self):
        n = 10**100 + 1
        result = compare(n, [1, 7])
        self.assertEqual(result.odd_weight, 2 * n)
        self.assertEqual(result.difference, 4 + 12 * (n - 6))

    def test_sparse_huge_even(self):
        n = 10**100
        result = compare(n, [9, n - 1])
        self.assertEqual(result.difference, 4 * n)
        self.assertEqual(result.even_weight, 2 + 10 * (n - 10))

    def test_cyclic_rotation_invariance(self):
        for n in (2, 5, 13, 40):
            marks = list(range(0, n, 3))
            expected = compare(n, marks)
            for offset in range(n):
                self.assertEqual(compare(n, sorted((m + offset) % n for m in marks)),
                                 expected)

    def test_validates(self):
        for length, marks in ((-1, []), (True, []), (0, [0]), (5, [1, 1]), (5, [3, 1]),
                              (5, [-3]), (5, [5]), (5, [False]), (2.0, [])):
            with self.assertRaises(ValueError):
                compare(length, marks)


if __name__ == '__main__':
    unittest.main()
