# ---------------------------------------------
# Product Class: Burger 🍔
# ---------------------------------------------
class Burger:
    def __init__(self):
        # Default burger properties
        self.size = None
        self.cheese = False
        self.pepperoni = False
        self.lettuce = False
        self.tomato = False

    def __str__(self):
        """String representation of burger details"""
        return (f"Burger size: {self.size}, "
                f"Cheese: {self.cheese}, "
                f"Pepperoni: {self.pepperoni}, "
                f"Lettuce: {self.lettuce}, "
                f"Tomato: {self.tomato}")


# ---------------------------------------------
# Builder Class: BurgerBuilder 👷‍♂️
# ---------------------------------------------
class BurgerBuilder:
    def __init__(self, size):
        # Initialize burger object with given size
        self.burger = Burger()
        self.burger.size = size

    def add_cheese(self):
        self.burger.cheese = True
        return self  # Returning self → enables method chaining

    def add_pepperoni(self):
        self.burger.pepperoni = True
        return self

    def add_lettuce(self):
        self.burger.lettuce = True
        return self

    def add_tomato(self):
        self.burger.tomato = True
        return self

    def build(self):
        """Returns the final burger object"""
        return self.burger


# ---------------------------------------------
# Usage of Builder Pattern
# ---------------------------------------------
# Create a customized burger using chained methods
burger = (
    BurgerBuilder("Large")
    .add_cheese()
    .add_pepperoni()
    .add_tomato()
    .build()
)

print(burger)
