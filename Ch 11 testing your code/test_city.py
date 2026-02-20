import unittest
from city_functions import ccp


class CityFunTest(unittest.TestCase):
    """Testing ccp functions"""

    def test_city_country(self):
        """Do city like 'Tehran, Iran' works?"""
        city_test = ccp("tehran", "iran")
        self.assertEqual(city_test, "Tehran, Iran")

    def test_city_country_population(self):
        """Do examples like 'Tehran, Iran, 10000000' works?"""
        city_test = ccp("tehran", "iran", 10000000)
        self.assertEqual(city_test, "Tehran, Iran, 10000000")


if __name__ == "__main__":
    unittest.main()
