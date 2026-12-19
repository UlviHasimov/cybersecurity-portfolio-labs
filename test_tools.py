import io
import socket
import unittest
from password_check import advice, lookup
from port_review import check, parse_ports

class FakeResponse:
    def __init__(self, data): self.data=data
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def read(self, size): return self.data

class ToolsTest(unittest.TestCase):
    def test_password_advice(self):
        self.assertTrue(any('15' in s for s in advice('123')))
    def test_pwned_lookup_without_network(self):
        import hashlib
        digest=hashlib.sha1(b'example').hexdigest().upper()
        count=lookup('example',lambda req,timeout:FakeResponse((digest[5:]+':42\r\n').encode()))
        self.assertEqual(count,42)
    def test_port_validation(self):
        self.assertEqual(parse_ports('443,22,22'),[22,443])
    def test_open_local_port(self):
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0)); sock.listen()
            self.assertEqual(check('127.0.0.1',sock.getsockname()[1],1)['result'],'open')
if __name__=='__main__': unittest.main()
