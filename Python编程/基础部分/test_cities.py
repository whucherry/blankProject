from Python编程.基础部分.city_functions import country_city
import unittest

'''
#11-1
class CityCountryTest(unittest.TestCase):
    def test_city_country(self):
        cc = country_city("Santiage","Chile")
        self.assertEqual(cc,"Santiage,Chile")

if __name__ == '__main__':
    unittest.main()
'''

#11-2
class CityCountryPopulation(unittest.TestCase):
    def test_city_country_population(self):
        ccp = country_city("santiage","chile","population=5000000")
        self.assertEqual(ccp,"santiage,chilepopulation=5000000")

if __name__ == '__main__':
    unittest.main()