import unittest

from fastapi_project.testing.add_function import add


class TestExample(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
