import random


class Dice:
    """
    represent a simple dice and it's functions
    """

    def __init__(self, sides=6):
        self.sides = sides

    def role_dice(self):
        """
        Show dice number
        """
        print(random.randint(1, self.sides))


dice_man = Dice()
dice_man.role_dice()
