import unittest

from part1 import get_invalid, is_invalid
from part2 import get_repeated_at_least_twice, repeated_at_least_twice


class TestDay2(unittest.TestCase):
    def test_get_invalid(self):
        cases = [
            (11, 12, 11),
            (11, 22, 33),
            (998, 1012, 1010),
            (1188511880, 1188511890, 1188511885),
        ]

        for a, b, expected in cases:
            with self.subTest(a=a, b=b, expected=expected):
                self.assertEqual(get_invalid(a, b), expected)

    def test_get_repeated_at_least_twice(self):
        cases = [
            (11, 12, 11),
            (11, 22, 33),
            (998, 1012, 1010 + 999),
            (1188511880, 1188511890, 1188511885),
            (824824821, 824824827, 824824824),
        ]

        for a, b, expected in cases:
            with self.subTest(a=a, b=b, expected=expected):
                self.assertEqual(get_repeated_at_least_twice(a, b), expected)

    def test_is_invalid(self):
        cases = [
            (11, True),
            (112, False),
            (1188511885, True),
        ]

        for a, expected in cases:
            with self.subTest(a=a, expected=expected):
                self.assertEqual(is_invalid(a), expected)

    def test_repeated_at_least_twice(self):
        cases = [
            (12341234, True),
            (112, False),
            (118851188522222, False),
            (1212121212, True),
            (123, False),
        ]

        for a, expected in cases:
            with self.subTest(a=a, expected=expected):
                self.assertEqual(repeated_at_least_twice(a), expected)


if __name__ == "__main__":
    unittest.main()
