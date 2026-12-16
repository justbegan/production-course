import unittest
from app import response


class RoutesTest(unittest.TestCase):
    def test_routes(self):
        self.assertEqual(response("/", "release-1"), ("200 OK", "release-1\n"))
        self.assertEqual(response("/", "release-2"), ("200 OK", "release-2\n"))
        self.assertEqual(response("/error"), ("500 Internal Server Error", "controlled error\n"))
        self.assertEqual(response("/missing"), ("404 Not Found", "not found\n"))
