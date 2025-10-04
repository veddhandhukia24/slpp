

class Product:
    """
    Represents a single product in the inventory.
    """
    def __init__(self, product_id, name, category, price, quantity):
        """
        Initializes a Product object.
        - product_id: A unique identifier for the product (e.g., "SHOE001").
        - name: The name of the product (e.g., "Running Shoes").
        - category: The category of the product (e.g., "Shoes").
        - price: The price of the product.
        - quantity: The number of items in stock.
        """
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def __str__(self):
        """
        Returns a string representation of the product for easy printing.
        This is what gets called when you do print(product_object).
        """
        return (f"ID: {self.product_id}, Name: {self.name}, "
                f"Category: {self.category}, Price: ${self.price:.2f}, "
                f"Quantity: {self.quantity}")

    def update_quantity(self, amount):
        """
        Updates the product's quantity.
        - amount: The number to add (positive) or remove (negative).
        Returns True if successful, False otherwise.
        """
        if self.quantity + amount >= 0:
            self.quantity += amount
            return True
        else:
            print(f"Error: Not enough stock for {self.name}. "
                  f"Cannot remove {-amount} items when only {self.quantity} are available.")
            return False