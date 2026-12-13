import unittest, re
from itertools import product
from matcher import *

class TestMatcher(unittest.TestCase):
    def test_exhaustive(self):
        count = 0
        for pattern, expression in EXAMPLES.items():
            alphabet = '01' if pattern == '01*0' else 'ab'
            for n in range(7):
                for chars in product(alphabet, repeat=n):
                    word = ''.join(chars)
                    self.assertEqual(matches([expression], word), re.fullmatch(pattern, word) is not None, (pattern, word))
                    count += 1
        print(f'{count} comparisons passed')
    def test_epsilon(self):
        self.assertTrue(matches([EPS], ''))
        self.assertFalse(matches([EPS], 'a'))
        self.assertTrue(matches([star(EPS)], ''))
        self.assertFalse(matches([star(EPS)], 'a'))
    def test_empty_alternatives(self):
        self.assertFalse(matches([], ''))
        self.assertFalse(matches([], 'a'))

if __name__ == '__main__': unittest.main()
