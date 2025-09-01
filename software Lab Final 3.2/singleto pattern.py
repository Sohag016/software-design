class RestaurantKitchen:
    # Step 1: Store the single instance
    _instance = None

    def __new__(cls):
        # Step 2: Create the instance if it doesn't exist yet
        if cls._instance is None:
            print("Initializing the restaurant kitchen...")
            cls._instance = super(RestaurantKitchen, cls).__new__(cls)
            cls._instance.orders = []  # Shared order list for all waiters
        return cls._instance  # Always return the same instance

    def place_order(self, order):
        """Adds a new order to the kitchen"""
        self.orders.append(order)
        print(f"Order received: {order}")

    def show_orders(self):
        """Displays all pending orders"""
        print("Current Orders:", self.orders)


# Step 3: Create two waiter objects
waiter1 = RestaurantKitchen()
waiter2 = RestaurantKitchen()

# Step 4: Place orders using both waiter objects
waiter1.place_order("Pasta")
waiter2.place_order("Pizza")
waiter1.place_order("Burger")

# Step 5: Show all orders (shared kitchen)
waiter1.show_orders()

# Step 6: Check if both waiter objects refer to the same kitchen instance
print(waiter1 == waiter2)  # Output: True
