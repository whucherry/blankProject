import unittest
from Python编程.基础部分.Employe import Employee

class TestEmploye(unittest.TestCase):
    def setUp(self):
        self.my_employee = Employee("s","d",65000)
    def test_give_default_raise(self):
        self.my_employee.give_rise(s_increase=5000)
        self.assertEqual(self.my_employee.salary,70000)
    def test_give_custiom_raise(self):
        self.my_employee.give_rise(s_increase=10000)
        self.assertEqual(self.my_employee.salary,75000)

if __name__ == "__main__":
    unittest.main()
