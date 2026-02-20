class Employee:
    """Summarize about an employee"""

    def __init__(self, first, last, salary):
        """Assign attributes"""
        self.firstname = first
        self.lastname = last
        self.salary = salary

    def give_raise(self, amount=5000):
        """Raise salary by amount"""
        self.salary += amount
