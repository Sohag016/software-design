# Product Class: Computer
class Computer:
    def __init__(self):
        self.processor = None
        self.ram = None
        self.storage = None
        self.graphics_card = None
        self.operating_system = None

    def __str__(self):
        return (f"Computer Configuration:\n"
                f"Processor: {self.processor}\n"
                f"RAM: {self.ram}\n"
                f"Storage: {self.storage}\n"
                f"Graphics Card: {self.graphics_card}\n"
                f"Operating System: {self.operating_system}")

# Builder Class
class ComputerBuilder:
    def __init__(self, processor, ram):
        # Required attributes
        self.computer = Computer()
        self.computer.processor = processor
        self.computer.ram = ram

    def add_storage(self, storage):
        self.computer.storage = storage
        return self

    def add_graphics_card(self, graphics_card):
        self.computer.graphics_card = graphics_card
        return self

    def add_operating_system(self, os):
        self.computer.operating_system = os
        return self

    def build(self):
        return self.computer

# Usage Example
if __name__ == "__main__":
    # Building a high-end computer
    high_end_pc = (ComputerBuilder("Intel Core i9", "32GB")
                   .add_storage("2TB SSD")
                   .add_graphics_card("NVIDIA RTX 4090")
                   .add_operating_system("Windows 11 Pro")
                   .build())

    # Building a budget computer
    budget_pc = (ComputerBuilder("Intel Core i5", "8GB")
                 .add_storage("512GB SSD")
                 .add_operating_system("Ubuntu 24.04 LTS")
                 .build())

    print(high_end_pc)
    print("-" * 50)
    print(budget_pc)
