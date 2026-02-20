class User:
    """
    simplify a user account
    """

    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.login_attempts = 0

    def greet_user(self):
        print(f"Hi {self.first_name.title()} {self.last_name.title()}")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


class Privilege:
    def __init__(self, privilege):
        self.privilege = privilege

    def describe_privilege(self):
        """
        Describe admin privilege
        """
        for privilege in self.privilege:
            print(f"{privilege}")


class Admin(User):
    """
    user with privilege
    """

    def __init__(self, first_name, last_name):
        """
        adding privilege
        """
        super().__init__(first_name, last_name)
        self.privilege = Privilege
