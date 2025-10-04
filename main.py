

from inventory import Inventory
from product import Product

def show_menu():
    """Prints the main menu options."""
    print("\n--- Inventory Management System ---")
    print("1. Add a new product")
    print("2. Delete a product")
    print("3. Increase product quantity")
    print("4. Decrease product quantity")
    print("5. View all products")
    print("6. Exit")
    print("-----------------------------------")

def main():
    """The main function to run the application."""
    inventory = Inventory()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
           
            try:
                p_id = input("Enter Product ID: ")
                name = input("Enter Product Name: ")
                category = input("Enter Product Category: ")
                price = float(input("Enter Product Price: "))
                quantity = int(input("Enter Product Quantity: "))
                new_product = Product(p_id, name, category, price, quantity)
                inventory.add_product(new_product)
            except ValueError:
                print("❌ Error: Invalid input for price or quantity. Please enter numbers.")

        elif choice == '2':
            
            p_id = input("Enter the Product ID to delete: ")
            inventory.delete_product(p_id)

        elif choice == '3':
            
            try:
                p_id = input("Enter the Product ID to update: ")
                amount = int(input("Enter the quantity to add: "))
                if amount <= 0:
                    print("❌ Error: Please enter a positive number to add.")
                else:
                    inventory.update_product_quantity(p_id, amount)
            except ValueError:
                print("❌ Error: Please enter a valid number for the quantity.")

        elif choice == '4':
            
            try:
                p_id = input("Enter the Product ID to update: ")
                amount = int(input("Enter the quantity to remove: "))
                if amount <= 0:
                    print("❌ Error: Please enter a positive number to remove.")
                else:
                    
                    inventory.update_product_quantity(p_id, -amount)
            except ValueError:
                print("❌ Error: Please enter a valid number for the quantity.")

        elif choice == '5':
            
            inventory.display_inventory()
            
        elif choice == '6':
            
            print("Exiting the Inventory Management System. Goodbye!")
            break
            
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()