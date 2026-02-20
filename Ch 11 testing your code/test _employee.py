import unittest
from employee import Employee


class TestEmployeeFun(unittest.TestCase):
    """Test functions in Employee class"""

    def setUp(self):
        """Set up an employee for all testing blows"""
        self.first_employee = Employee("amirreza", "kazemi", 10_000)

    def test_default_raise(self):
        self.first_employee.give_raise()
        self.assertEqual(15000, self.first_employee.salary)

    def test_custom_raise(self):
        self.first_employee.give_raise(2999)
        self.assertEqual(self.first_employee.salary, 12999)


if __name__ == "__main__":
    unittest.main()
