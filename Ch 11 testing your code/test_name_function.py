import unittest
from name_function import get_fullname


class NameTestCase(unittest.TestCase):
    """Tests for name_function.py"""

    def test_first_last_name(self):
        """Do names like 'Jolyn joestar' Works"""
        formatted_name = get_fullname("jolyn", "joestar")
        self.assertEqual(formatted_name, "Jolyn Joestar")

    def test_first_last_middle_name(self):
        """Do names like 'Joseph Jojo joestar' works"""
        formatted_name = get_fullname('joseph', 'joestar', 'jojo')
        self.assertEqual(formatted_name, "Joseph Jojo Joestar")


if __name__ == '__main__':
    unittest.main()
