import unittest

from instaloader.__main__ import filterstr_to_filterfunc
from instaloader.exceptions import InvalidArgumentException


class DummyItem:
    foo = None

    def __init__(self, foo):
        self.foo = foo


class TestFilterSandbox(unittest.TestCase):
    def test_filter_basic(self):
        f = filterstr_to_filterfunc("foo == 1", DummyItem)
        self.assertTrue(f(DummyItem(1)))
        self.assertFalse(f(DummyItem(2)))

    def test_filter_blocks_private_attributes(self):
        with self.assertRaises(InvalidArgumentException):
            filterstr_to_filterfunc("foo.__class__", DummyItem)


if __name__ == "__main__":
    unittest.main()

