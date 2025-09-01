from abc import ABC, abstractmethod

# ---------------------------------------
# Step 1: Abstract Class with Template Method
# ---------------------------------------
class TongMama(ABC):
    def prepare_recipe(self):
        # Template Method defines the steps
        self.boil_water()      # Step 1
        self.brew()            # Step 2 (implemented by subclass)
        self.pour_in_cup()     # Step 3
        self.add_masala()      # Step 4 (implemented by subclass)

    def boil_water(self):
        print("Boiling water")

    def pour_in_cup(self):
        print("Pouring into cup")

    @abstractmethod
    def brew(self):
        pass

    @abstractmethod
    def add_masala(self):
        pass


# ---------------------------------------
# Step 2: Concrete Classes
# ---------------------------------------
class Tea(TongMama):
    def brew(self):
        print("Steeping the tea")

    def add_masala(self):
        print("Adding lemon")


class Coffee(TongMama):
    def brew(self):
        print("Dripping coffee through filter")

    def add_masala(self):
        print("Adding sugar and milk")


# ---------------------------------------
# Step 3: Client Code
# ---------------------------------------
print("Making tea...")
tea = Tea()
tea.prepare_recipe()

print("\nMaking coffee...")
coffee = Coffee()
coffee.prepare_recipe()
