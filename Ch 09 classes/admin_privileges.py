from users import User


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
