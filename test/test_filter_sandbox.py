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
        with self.assertRaises(InvalidArgumentException):
            filterstr_to_filterfunc("foo._private", DummyItem)
        with self.assertRaises(InvalidArgumentException):
            filterstr_to_filterfunc("foo.__getattribute__('__class__')", DummyItem)
        with self.assertRaises(InvalidArgumentException):
            filterstr_to_filterfunc("(1).__class__", DummyItem)

    def test_filter_blocks_builtin_names(self):
        with self.assertRaises(InvalidArgumentException):
            filterstr_to_filterfunc("len(foo) > 0", DummyItem)
        with self.assertRaises(InvalidArgumentException):
            filterstr_to_filterfunc("__import__('os')", DummyItem)


if __name__ == "__main__":
    unittest.main()
