
from product import Product

class Inventory:
    """
    Manages the collection of all products.
    """
    def __init__(self):
        """
        Initializes the Inventory, which holds a dictionary of products.
        The dictionary key will be the product_id for fast lookups.
        """
        self.products = {}  

    def add_product(self, product):
        """
        Adds a new product to the inventory.
        - product: A Product object.
        """
        if product.product_id in self.products:
            print(f"Error: Product with ID '{product.product_id}' already exists.")
        else:
            self.products[product.product_id] = product
            print(f"✅ Success: '{product.name}' added to inventory.")

    def delete_product(self, product_id):
        """
        Deletes a product from the inventory using its ID.
        """
        if product_id in self.products:
            removed_product_name = self.products[product_id].name
            del self.products[product_id]
            print(f"✅ Success: '{removed_product_name}' has been deleted.")
        else:
            print(f"❌ Error: Product with ID '{product_id}' not found.")

    def update_product_quantity(self, product_id, amount):
        """
        Updates the quantity of a specific product.
        - product_id: The ID of the product to update.
        - amount: The number to add (positive) or remove (negative).
        """
        if product_id in self.products:
            product = self.products[product_id]
            if product.update_quantity(amount):
                print(f"✅ Success: Quantity for '{product.name}' updated to {product.quantity}.")
        else:
            print(f"❌ Error: Product with ID '{product_id}' not found.")
            
    def display_inventory(self):
        """
        Displays all products currently in the inventory.
        """
        print("\n--- Current Inventory ---")
        if not self.products:
            print("The inventory is currently empty.")
        else:
            for product in self.products.values():
                print(product)
        print("-------------------------\n")