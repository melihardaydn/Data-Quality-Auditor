import unittest
from app import audit
class Tests(unittest.TestCase):
    def test_audit(self):
        self.assertEqual(audit([{'a':'1'},{'a':'1'},{'a':''}],['a']),{'rows':3,'missing':{'a':1},'duplicates':1})
    def test_empty(self): self.assertEqual(audit([],['a'])['rows'],0)
