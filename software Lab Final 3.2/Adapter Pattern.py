# Step 1: Define the Target interface (expected by client)
class Target:
    def request(self):
        return "Target: Default behavior"


# Step 2: Create an Adaptee with a different method
class Adaptee:
    def specific_request(self):
        return "Adaptee: Special behavior"


# Step 3: Create the Adapter to bridge the gap
class Adapter(Target):
    def __init__(self, adaptee: Adaptee):
        self.adaptee = adaptee

    def request(self):
        # Translating the Adaptee's method to match Target's interface
        return self.adaptee.specific_request()


# Step 4: Client code
def client_code(target: Target):
    print(target.request())


# Using the Target class directly
print("=== Using Target Directly ===")
target = Target()
client_code(target)

# Using the Adaptee through the Adapter
print("\n=== Using Adaptee via Adapter ===")
adaptee = Adaptee()
adapter = Adapter(adaptee)
client_code(adapter)
