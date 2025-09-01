from abc import ABC, abstractmethod

# ---------------------------------------
# Step 1: Define the interface
# ---------------------------------------
class Image(ABC):
    @abstractmethod
    def display(self):
        pass


# ---------------------------------------
# Step 2: Real object (loads image from disk)
# ---------------------------------------
class RealImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self._load_image_from_disk()

    def _load_image_from_disk(self):
        print(f"Loading {self.filename} from disk...")

    def display(self):
        print(f"Displaying {self.filename}")


# ---------------------------------------
# Step 3: Proxy object (loads images on demand)
# ---------------------------------------
class ProxyImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.real_image = None  # No image loaded yet (lazy loading)

    def display(self):
        if self.real_image is None:
            # Load only when needed
            self.real_image = RealImage(self.filename)
        self.real_image.display()


# ---------------------------------------
# Step 4: Client code
# ---------------------------------------
def client_code(image: Image):
    image.display()


# ---------------------------------------
# Using the proxy (not RealImage directly)
# ---------------------------------------
proxy_image = ProxyImage("high_res_photo.jpg")

print("First call (image will load):")
client_code(proxy_image)  # Loads + displays

print("\nSecond call (image is cached):")
client_code(proxy_image)  # Only displays (no loading)
