import base64

import unittest2 as unittest

from backup import *  # noqa


class BackupTestCase(unittest.TestCase):
    def test_stub(self):
        self.assertEqual(1, 1)

    def test_make_auth_header_uses_email_and_token(self):
        header = make_auth_header("user@example.com", "my-api-token")  # noqa
        expected = base64.b64encode(
            b"user@example.com:my-api-token"
        ).decode("utf_8")
        self.assertEqual(header, {"Authorization": "Basic %s" % expected})


if __name__ == '__main__':
    unittest.main()
