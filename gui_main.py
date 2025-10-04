import tkinter as tk
from tkinter import ttk, messagebox
from product import Product
from inventory import Inventory

class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Inventory Manager")
        self.root.geometry("1100x700")
        self.root.resizable(True, True)

        self.inventory = Inventory()
        
        self._load_dummy_data()

        self.style = ttk.Style()
        self.style.theme_use('clam')

        self.style.configure('TFrame', background='#e0e0e0')
        self.style.configure('TLabelFrame', background='#e0e0e0', foreground='#333333', font=('Arial', 10, 'bold'))
        self.style.configure('TLabel', background='#e0e0e0', foreground='#333333')
        self.style.configure('TButton', font=('Arial', 9, 'bold'), foreground='#333333', background='#cccccc')
        self.style.map('TButton', 
                       background=[('active', '#b3b3b3')],
                       foreground=[('active', '#000000')])
        self.style.configure('Treeview.Heading', font=('Arial', 10, 'bold'), background='#a0a0a0', foreground='white')
        self.style.configure('Treeview', font=('Arial', 9), rowheight=25)
        
       
        self.sort_by_var = tk.StringVar(value="ID")
        self.descending_var = tk.BooleanVar(value=False)
        

        self.create_widgets()
        self.update_inventory_display()

    def _load_dummy_data(self):
        self.inventory.add_product(Product("SLIP08", "Rainny wear slippers", "Footwear", 399, 150))
        self.inventory.add_product(Product("BAG002", "Leather Black Backpack", "Bags", 1999, 65))
        self.inventory.add_product(Product("WATCH003", "Smart Watch X", "Electronics", 999, 40))
        self.inventory.add_product(Product("SHIRT004", "Cotton White T-Shirt", "Apparel", 499, 200))
        self.inventory.add_product(Product("SHIRT005", "Cotton Black T-Shirt", "Apparel", 459, 90))
        messagebox.showinfo("Inventory Management System", "Inventory Launched successfully.")

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill="both", expand=True)

        top_frame = ttk.Frame(main_frame, padding="10")
        top_frame.pack(fill="x", pady=10)

        input_frame = ttk.LabelFrame(top_frame, text="Product Information", padding="15")
        input_frame.pack(side="left", padx=10, fill="x", expand=True)

        labels_data = [("Product ID:", "id_entry"), ("Name:", "name_entry"), ("Category:", "category_entry"), ("Price:", "price_entry"), ("Quantity:", "quantity_entry")]
        for i, (text, attr_name) in enumerate(labels_data):
            ttk.Label(input_frame, text=text).grid(row=i, column=0, padx=5, pady=3, sticky="w")
            entry = ttk.Entry(input_frame, width=35)
            entry.grid(row=i, column=1, padx=5, pady=3, sticky="ew")
            setattr(self, attr_name, entry)
        input_frame.columnconfigure(1, weight=1)

        action_button_frame = ttk.LabelFrame(top_frame, text="Actions", padding="15")
        action_button_frame.pack(side="right", padx=10, fill="y")
        
        ttk.Button(action_button_frame, text="Add New Product", command=self.add_product).pack(fill="x", pady=5)
        ttk.Button(action_button_frame, text="Delete Selected Product", command=self.delete_product).pack(fill="x", pady=5)
        ttk.Button(action_button_frame, text="Clear Input Fields", command=self.clear_fields).pack(fill="x", pady=5)

        
        search_sort_frame = ttk.LabelFrame(main_frame, text="Find & Organize", padding="10")
        search_sort_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(search_sort_frame, text="Search:").pack(side="left", padx=(0, 5))
        self.search_entry = ttk.Entry(search_sort_frame, width=30)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=5)
        self.search_entry.bind("<Return>", self.search_products)

        ttk.Button(search_sort_frame, text="Search", command=self.search_products).pack(side="left", padx=5)
        ttk.Button(search_sort_frame, text="Show All", command=self.clear_search).pack(side="left", padx=10)

       
        ttk.Separator(search_sort_frame, orient='vertical').pack(side='left', fill='y', padx=10, pady=5)

        ttk.Label(search_sort_frame, text="Sort by:").pack(side="left", padx=(0, 5))
        sort_options = ["ID", "Name", "Price", "Quantity"]
        sort_menu = ttk.Combobox(search_sort_frame, textvariable=self.sort_by_var, values=sort_options, state="readonly", width=10)
        sort_menu.pack(side="left", padx=5)
        sort_menu.bind("<<ComboboxSelected>>", self.update_inventory_display)

        desc_check = ttk.Checkbutton(search_sort_frame, text="Descending", variable=self.descending_var, command=self.update_inventory_display)
        desc_check.pack(side="left", padx=5)
        

        display_frame = ttk.LabelFrame(main_frame, text="Current Inventory Details", padding="15")
        display_frame.pack(fill="both", expand=True, pady=10)

        columns = ("ID", "Name", "Category", "Price", "Quantity")
        self.inventory_tree = ttk.Treeview(display_frame, columns=columns, show="headings", selectmode="browse")

        self.inventory_tree.heading("ID", text="Product ID", anchor="w")
        self.inventory_tree.heading("Name", text="Name", anchor="w")
        self.inventory_tree.heading("Category", text="Category", anchor="w")
        self.inventory_tree.heading("Price", text="Price", anchor="e")
        self.inventory_tree.heading("Quantity", text="Qty", anchor="center")

        self.inventory_tree.column("ID", width=100, minwidth=80, stretch=False)
        self.inventory_tree.column("Name", width=180, minwidth=120, stretch=True)
        self.inventory_tree.column("Category", width=120, minwidth=80, stretch=True)
        self.inventory_tree.column("Price", width=80, minwidth=60, stretch=False, anchor="e")
        self.inventory_tree.column("Quantity", width=60, minwidth=40, stretch=False, anchor="center")

        tree_scrollbar = ttk.Scrollbar(display_frame, orient="vertical", command=self.inventory_tree.yview)
        self.inventory_tree.configure(yscrollcommand=tree_scrollbar.set)
        
        self.inventory_tree.pack(side="left", fill="both", expand=True)
        tree_scrollbar.pack(side="right", fill="y")

        qty_button_frame = ttk.Frame(display_frame, padding="5")
        qty_button_frame.pack(side="right", fill="y", padx=5)

        ttk.Button(qty_button_frame, text="+", command=lambda: self.adjust_quantity(1), width=4).pack(pady=5, fill="x")
        ttk.Button(qty_button_frame, text="-", command=lambda: self.adjust_quantity(-1), width=4).pack(pady=5, fill="x")
        ttk.Label(qty_button_frame, text="Select item and click +/- to adjust quantity").pack(pady=10, fill="x")

        self.inventory_tree.bind("<Double-1>", self.load_selected_product_into_fields)

    def search_products(self, event=None):
        self.update_inventory_display()
    
    def clear_search(self):
        self.search_entry.delete(0, tk.END)
        self.update_inventory_display()

    def add_product(self):
        p_id = self.id_entry.get().strip().upper()
        name = self.name_entry.get().strip()
        category = self.category_entry.get().strip()
        price_str = self.price_entry.get().strip()
        quantity_str = self.quantity_entry.get().strip()

        if not all([p_id, name, category, price_str, quantity_str]):
            messagebox.showerror("Input Error", "All product fields are required.")
            return

        try:
            price, quantity = float(price_str), int(quantity_str)
            if price < 0 or quantity < 0: raise ValueError("Values cannot be negative.")
        except ValueError as e:
            messagebox.showerror("Input Error", f"Invalid input for price or quantity: {e}.")
            return

        if p_id in self.inventory.products:
            messagebox.showwarning("Duplicate ID", f"Product ID '{p_id}' already exists.")
            return
            
        new_product = Product(p_id, name, category, price, quantity)
        self.inventory.add_product(new_product)
        messagebox.showinfo("Success", f"Product '{name}' added successfully!")
        self.update_inventory_display()
        self.clear_fields()

    def delete_product(self):
        selected_item = self.inventory_tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select a product to delete.")
            return

        p_id, product_name = self.inventory_tree.item(selected_item, 'values')[0:2]
        if messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete '{product_name}' (ID: {p_id})?"):
            self.inventory.delete_product(p_id)
            messagebox.showinfo("Success", f"Product '{product_name}' deleted.")
            self.update_inventory_display()
        
    def adjust_quantity(self, amount):
        selected_item = self.inventory_tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select a product to adjust.")
            return

        p_id = self.inventory_tree.item(selected_item, 'values')[0]
        product = self.inventory.products.get(p_id)

        if product:
            if not product.update_quantity(amount):
                messagebox.showwarning("Quantity Error", f"Cannot decrease quantity for '{product.name}'. Not enough stock.")
        else:
            messagebox.showerror("Error", "Product not found.")
        self.update_inventory_display()
    
    # ### START OF MODIFIED `update_inventory_display` FOR SORTING ###
    def update_inventory_display(self, event=None):
        # Clear the treeview first
        for item in self.inventory_tree.get_children():
            self.inventory_tree.delete(item)

        # 1. Get current search and sort parameters from the UI
        search_term = self.search_entry.get().strip().lower()
        sort_by = self.sort_by_var.get()
        is_descending = self.descending_var.get()
        
        # 2. Filter products based on search term
        products_to_display = []
        if search_term:
            for product in self.inventory.products.values():
                if (search_term in product.product_id.lower() or
                    search_term in product.name.lower() or
                    search_term in product.category.lower()):
                    products_to_display.append(product)
        else:
            products_to_display = list(self.inventory.products.values())

        # 3. Sort the filtered list
        if sort_by == "ID":
            key_func = lambda p: p.product_id.lower()
        elif sort_by == "Name":
            key_func = lambda p: p.name.lower()
        elif sort_by == "Price":
            key_func = lambda p: p.price
        elif sort_by == "Quantity":
            key_func = lambda p: p.quantity
        else:
            key_func = lambda p: p.product_id # Default
        
        products_to_display.sort(key=key_func, reverse=is_descending)

        # 4. Populate the Treeview with the sorted list
        if not products_to_display:
            msg = "No matching products found." if search_term else "Inventory is empty."
            self.inventory_tree.insert("", "end", values=("", "", msg, "", ""), tags=('empty',))
            self.inventory_tree.tag_configure('empty', foreground='grey', font=('Arial', 10, 'italic'))
        else:
            for product in products_to_display:
                self.inventory_tree.insert("", "end", values=(product.product_id, product.name, product.category, f"₹{product.price:.2f}", product.quantity))
    # ### END OF MODIFIED `update_inventory_display` ###
                                           
    def clear_fields(self):
        for entry in [self.id_entry, self.name_entry, self.category_entry, self.price_entry, self.quantity_entry]:
            entry.delete(0, tk.END)
        self.id_entry.focus_set()

    def load_selected_product_into_fields(self, event):
        selected_item = self.inventory_tree.selection()
        if selected_item:
            values = self.inventory_tree.item(selected_item, 'values')
            if values and values[0]:
                self.clear_fields()
                self.id_entry.insert(0, values[0])
                self.name_entry.insert(0, values[1])
                self.category_entry.insert(0, values[2])
                self.price_entry.insert(0, values[3].replace('₹', ''))
                self.quantity_entry.insert(0, values[4])

if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()