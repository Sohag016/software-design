from abc import ABC, abstractmethod

# Component
class FileSystemComponent(ABC):

    @abstractmethod
    def show_details(self):
        pass


# Leaf
class File(FileSystemComponent):
    def __init__(self, name):
        self.name = name

    def show_details(self):
        print(f"File: {self.name}")


# Composite
class Folder(FileSystemComponent):
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, component: FileSystemComponent):
        self.children.append(component)

    def remove(self, component: FileSystemComponent):
        self.children.remove(component)

    def show_details(self):
        print(f"Folder: {self.name}")
        for child in self.children:
            child.show_details()  # Recursive call!


# Client code
def client_code(component: FileSystemComponent):
    component.show_details()


# Create files
file1 = File("file1.txt")
file2 = File("file2.txt")
file3 = File("file3.txt")

# Create folders
folder1 = Folder("Folder1")
folder2 = Folder("Folder2")

# Add files to folders
folder1.add(file1)
folder1.add(file2)
folder2.add(file3)
folder2.add(folder1)  # Folder inside another folder (nesting!)

# Show details
print("Details of Folder2:")
client_code(folder2)

print("\nDetails of Folder1:")
client_code(folder1)
