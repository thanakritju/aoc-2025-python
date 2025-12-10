import unittest

from part1 import helper
from part2 import util


class Test(unittest.TestCase):
    def test_helper(self):
        cases = [
            (0, 0),
        ]

        for a, expected in cases:
            with self.subTest(a=a, expected=expected):
                self.assertEqual(helper(a), expected)

    def test_util(self):
        cases = [
            (0, 0, 0),
        ]

        for a, b, expected in cases:
            with self.subTest(a=a, b=b, expected=expected):
                self.assertEqual(util(a, b), expected)


if __name__ == "__main__":
    unittest.main()
