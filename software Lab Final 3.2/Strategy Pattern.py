from abc import ABC, abstractmethod

# ---------------------------------------
# Step 1: Define the Strategy Interface
# ---------------------------------------
class TravelStrategy(ABC):
    @abstractmethod
    def travel(self):
        pass


# ---------------------------------------
# Step 2: Implement Concrete Strategies
# ---------------------------------------
class CarStrategy(TravelStrategy):
    def travel(self):
        return "Traveling by Car: Fast but costly."


class BusStrategy(TravelStrategy):
    def travel(self):
        return "Traveling by Bus: Affordable but slow."


class BikeStrategy(TravelStrategy):
    def travel(self):
        return "Traveling by Bike: Eco-friendly but tiring."


# ---------------------------------------
# Step 3: Create the Context
# ---------------------------------------
class TravelContext:
    def __init__(self, strategy: TravelStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: TravelStrategy):
        self.strategy = strategy

    def travel(self):
        return self.strategy.travel()


# ---------------------------------------
# Step 4: Client code
# ---------------------------------------
if __name__ == "__main__":
    # User selects Car as travel method
    travel = TravelContext(CarStrategy())
    print(travel.travel())

    # User changes strategy to Bus
    travel.set_strategy(BusStrategy())
    print(travel.travel())

    # User switches to Bike
    travel.set_strategy(BikeStrategy())
    print(travel.travel())
