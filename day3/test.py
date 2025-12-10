import unittest

from part1 import rating
from part2 import rating_v2


class Test(unittest.TestCase):
    def test_rating(self):
        cases = [
            ("987654321111111", 98),
            ("811111111111119", 89),
            ("234234234234278", 78),
            ("818181911112111", 92),
        ]

        for a, expected in cases:
            with self.subTest(a=a, expected=expected):
                self.assertEqual(rating(a), expected)

    def test_rating_v2(self):
        cases = [
            ("987654321111111", 987654321111),
            ("811111111111119", 811111111119),
            ("234234234234278", 434234234278),
            ("818181911112111", 888911112111),
        ]

        for a, expected in cases:
            with self.subTest(a=a, expected=expected):
                self.assertEqual(rating_v2(a), expected)


if __name__ == "__main__":
    unittest.main()
