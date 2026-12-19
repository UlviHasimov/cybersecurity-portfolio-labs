import unittest
from phishing_checker import inspect

class CheckerTests(unittest.TestCase):
    def test_ip_and_http(self):
        self.assertEqual(len(inspect('http://192.0.2.1/login')['signals']), 2)
    def test_userinfo(self):
        self.assertTrue(any('@' in x for x in inspect('https://trusted.example@evil.example/')['signals']))
    def test_invalid_port(self):
        self.assertFalse(inspect('https://example.com:bad/')['valid'])
    def test_not_verdict(self):
        self.assertIn('not a verdict', inspect('https://example.com')['note'])
if __name__ == '__main__': unittest.main()
