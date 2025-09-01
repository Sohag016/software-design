# Step 1: Interface (Abstract Class) তৈরি করা
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def draw(self):
        """Every shape must implement this draw method"""
        pass


# Step 2: Concrete Classes তৈরি করা (Shape Interface ইমপ্লিমেন্ট করে)
class Rectangle(Shape):
    def draw(self):
        return "Drawing a Rectangle"

class Square(Shape):
    def draw(self):
        return "Drawing a Square"

class Circle(Shape):
    def draw(self):
        return "Drawing a Circle"


# Step 3: Factory Class তৈরি করা
class ShapeFactory:
    @staticmethod
    def get_shape(shape_type):
        """Shape টাইপ অনুযায়ী সঠিক অবজেক্ট রিটার্ন করবে"""
        if shape_type.upper() == "CIRCLE":
            return Circle()
        elif shape_type.upper() == "RECTANGLE":
            return Rectangle()
        elif shape_type.upper() == "SQUARE":
            return Square()
        else:
            return None  # যদি শেপ না মেলে, None রিটার্ন করবে


# Step 4: Factory ব্যবহার করে Shape অবজেক্ট তৈরি করা
class FactoryPatternDemo:
    @staticmethod
    def main():
        # Factory অবজেক্ট তৈরি করা
        shape_factory = ShapeFactory()

        # Circle অবজেক্ট নিয়ে draw() মেথড কল করা
        shape1 = shape_factory.get_shape("CIRCLE")
        print(shape1.draw())  # Output: Drawing a Circle

        # Rectangle অবজেক্ট নিয়ে draw() মেথড কল করা
        shape2 = shape_factory.get_shape("RECTANGLE")
        print(shape2.draw())  # Output: Drawing a Rectangle

        # Square অবজেক্ট নিয়ে draw() মেথড কল করা
        shape3 = shape_factory.get_shape("SQUARE")
        print(shape3.draw())  # Output: Drawing a Square


# Step 5: Main মেথড রান করা
if __name__ == "__main__":
    FactoryPatternDemo.main()
