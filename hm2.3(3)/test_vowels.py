import unittest

from CountVowels import count_vowels


class CountVowels(unittest.TestCase):
    def test_01_count_vowels(self):
        self.assertEqual(count_vowels('Thank you!'), 3)

    def test_02_count_vowels(self):
        self.assertEqual(count_vowels(''), 0)

    def test_03_count_vowels(self):
        self.assertEqual(count_vowels('hkhkhk!'), 0)

    def test_04_count_vowels(self):
        self.assertEqual(count_vowels('HAPPY NEW YEAR'), 4)

    def test_05_count_vowels(self):
        self.assertEqual(count_vowels('my nAme IS Liza'), 5)

    def test_06_count_vowels(self):
        self.assertEqual(count_vowels('02"*%0]'), 0)

if __name__ == "__main__":
    unittest.main()