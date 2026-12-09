import unittest
from validator import validate

class ValidationTests(unittest.TestCase):
    def check(self, amount='100', currency='CAD', seen=None):
        return validate({'id':'T1','amount':amount,'currency':currency}, set() if seen is None else seen)
    def test_valid(self): self.assertEqual(self.check(), 'accepted')
    def test_negative(self): self.assertEqual(self.check('-1'), 'invalid_amount')
    def test_zero(self): self.assertEqual(self.check('0'), 'invalid_amount')
    def test_limit(self): self.assertEqual(self.check('10000'), 'limit_exceeded')
    def test_above_limit(self): self.assertEqual(self.check('10001'), 'limit_exceeded')
    def test_currency(self): self.assertEqual(self.check(currency='EUR'), 'invalid_currency')
    def test_duplicate(self): self.assertEqual(self.check(seen={'T1'}), 'duplicate')
    def test_usd(self): self.assertEqual(self.check(currency='USD'), 'accepted')
