import unittest

from part1 import helper
from part2 import merge


class Test(unittest.TestCase):
    def test_helper(self):
        cases = [
            (0, 0),
        ]

        for a, expected in cases:
            with self.subTest(a=a, expected=expected):
                self.assertEqual(helper(a), expected)

    def test_merge(self):
        cases = [
            ([(1, 15)], (25, 30), [(1, 15), (25, 30)]),
            ([(5, 15)], (1, 2), [(1, 2), (5, 15)]),
            ([(1, 15)], (15, 30), [(1, 30)]),
            ([(1, 15)], (2, 10), [(1, 15)]),
            ([(1, 15), (25, 30)], (16, 17), [(1, 15), (16, 17), (25, 30)]),
        ]

        for a, b, expected in cases:
            with self.subTest(a=a, b=b, expected=expected):
                self.assertEqual(merge(a, b), expected)


if __name__ == "__main__":
    unittest.main()
