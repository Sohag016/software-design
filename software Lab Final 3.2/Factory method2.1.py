# Step 1: Create an Interface (Abstract Class for Menu Items)
from abc import ABC, abstractmethod

class MenuItem(ABC):
    @abstractmethod
    def prepare(self):
        """Every menu item must implement this prepare method"""
        pass


# Step 2: Create Concrete Classes Implementing the Interface
class VegMeal(MenuItem):
    def prepare(self):
        return "Preparing a Veg Meal 🍀"

class NonVegMeal(MenuItem):
    def prepare(self):
        return "Preparing a Non-Veg Meal 🍗"

class Drink(MenuItem):
    def prepare(self):
        return "Preparing a Drink 🥤"


# Step 3: Create a Factory Class
class MenuFactory:
    @staticmethod
    def get_item(item_type):
        """
        Factory method: Returns the requested menu item object.
        If item_type doesn't exist, returns None.
        """
        if item_type.upper() == "VEGMEAL":
            return VegMeal()
        elif item_type.upper() == "NONVEGMEAL":
            return NonVegMeal()
        elif item_type.upper() == "DRINK":
            return Drink()
        else:
            return None


# Step 4: Use the Factory to Get Objects of Concrete Classes
class RestaurantOrderDemo:
    @staticmethod
    def main():
        # Create the factory object
        menu_factory = MenuFactory()

        # Get a Veg Meal and prepare it
        item1 = menu_factory.get_item("VEGMEAL")
        print(item1.prepare())  # Output: Preparing a Veg Meal 🍀

        # Get a Non-Veg Meal and prepare it
        item2 = menu_factory.get_item("NONVEGMEAL")
        print(item2.prepare())  # Output: Preparing a Non-Veg Meal 🍗

        # Get a Drink and prepare it
        item3 = menu_factory.get_item("DRINK")
        print(item3.prepare())  # Output: Preparing a Drink 🥤

        # Try an invalid menu item
        item4 = menu_factory.get_item("DESSERT")
        if item4:
            print(item4.prepare())
        else:
            print("Sorry! Dessert is not available on the menu.")


# Step 5: Verify the Output
if __name__ == "__main__":
    RestaurantOrderDemo.main()
