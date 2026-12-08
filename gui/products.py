
import customtkinter as ctk
from models.product import RegularProduct, PerishableProduct
from tkinter import messagebox
from services.permission_manager import PermissionManager

class ProductsFrame(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        inventory_manager,
        supplier_manager,
        current_user
    ):
        super().__init__(parent, fg_color="transparent")

        self.inventory = inventory_manager
        self.supplier_manager = supplier_manager
        self.current_user = current_user

        self.create_header()
        self.create_statistics()
        self.create_products_table()

    # ================= HEADER =================

    def create_header(self):

        header_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header_frame.pack(
            fill="x",
            padx=25,
            pady=(20, 15)
        )

        title_frame = ctk.CTkFrame(
            header_frame,
            fg_color="transparent"
        )

        title_frame.pack(side="left")

        ctk.CTkLabel(
            title_frame,
            text="Products",
            font=("Arial", 30, "bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_frame,
            text="Manage your inventory and product information",
            font=("Arial", 13),
            text_color="gray"
        ).pack(anchor="w", pady=(5, 0))

        if PermissionManager.has_permission(
            self.current_user,
            "add_products"
        ):
            add_button = ctk.CTkButton(
                header_frame,
                text="+ Add Product",
                font=("Arial", 14, "bold"),
                width=150,
                height=40,
                command=self.show_add_product
            )

            add_button.pack(side="right")

    # ================= STATISTICS =================

    def create_statistics(self):

        products = self.inventory.get_all_products()

        total_products = len(products)

        total_stock = sum(
            product["quantity"] for product in products
        )

        low_stock = sum(
            1 for product in products
            if product["quantity"] <= 5
        )

        self.stats_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.stats_frame.pack(
            fill="x",
            padx=15,
            pady=10
        )

        self.stats_frame.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        statistics = [
            ("Total Products", total_products),
            ("Total Stock", total_stock),
            ("Low Stock Products", low_stock)
        ]

        for index, (title, value) in enumerate(statistics):

            self.create_stat_card(
                self.stats_frame,
                title,
                value,
                index
            )

    def refresh_statistics(self):

        # Remove old statistic cards only
        for widget in self.stats_frame.winfo_children():
            widget.destroy()

        products = self.inventory.get_all_products()

        total_products = len(products)

        total_stock = sum(
            product["quantity"] for product in products
        )

        low_stock = sum(
            1 for product in products
            if product["quantity"] <= 5
        )

        statistics = [
            ("Total Products", total_products),
            ("Total Stock", total_stock),
            ("Low Stock Products", low_stock)
        ]

        for index, (title, value) in enumerate(statistics):

            self.create_stat_card(
                self.stats_frame,
                title,
                value,
                index
            )
 
    # ================= PRODUCTS TABLE =================

    def create_products_table(self):

        table_container = ctk.CTkFrame(
            self,
            corner_radius=12
        )

        table_container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        # Table title
        ctk.CTkLabel(
            table_container,
            text="All Products",
            font=("Arial", 20, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 15)
        )

        # Search and Filter Section
        filter_frame = ctk.CTkFrame(table_container, fg_color="transparent")
        filter_frame.pack(fill="x", padx=15, pady=10)

        self.search_var = ctk.StringVar(value="")

        self.search_entry = ctk.CTkEntry(
            filter_frame,
            placeholder_text="Search products...",
            textvariable=self.search_var,
            width=250
        )
        self.search_entry.pack(side="left", padx=5)

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.load_products()
        )

        self.category_var = ctk.StringVar(value="All Categories")

        self.category_filter = ctk.CTkOptionMenu(
            filter_frame,
            values=["All Categories"],
            variable=self.category_var,
            command=lambda choice: self.load_products()
        )
        self.category_filter.pack(side="left", padx=10)

        self.sort_var = ctk.StringVar(value="Default")

        self.sort_filter = ctk.CTkOptionMenu(
            filter_frame,
            values=[
                "Default",
                "Name (A-Z)",
                "Name (Z-A)",
                "Price (Low-High)",
                "Price (High-Low)",
                "Quantity (Low-High)",
                "Quantity (High-Low)"
            ],
            variable=self.sort_var,
            command=lambda choice: self.load_products()
        )

        self.sort_filter.pack(side="left", padx=10)

        self.update_category_filter()

        # Table headers
        headers = [
            "ID",
            "Product Name",
            "Category",
            "Type",
            "Price",
            "Quantity",
            "Expiry Date",
            "Supplier",
            "Actions"
        ]

        header_frame = ctk.CTkFrame(
            table_container,
            fg_color=("#DCE6F1", "#29364A"),
            corner_radius=8
        )

        header_frame.pack(
            fill="x",
            padx=15,
            pady=(0, 5)
        )

        for column, header in enumerate(headers):

            header_frame.grid_columnconfigure(
                column,
                weight=1
            )

            ctk.CTkLabel(
                header_frame,
                text=header,
                font=("Arial", 12, "bold")
            ).grid(
                row=0,
                column=column,
                padx=5,
                pady=12,
                sticky="ew"
            )

        # Scrollable products area
        self.products_table = ctk.CTkScrollableFrame(
            table_container,
            fg_color="transparent"
        )

        self.products_table.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        self.load_products()


    def update_category_filter(self):

        products = self.inventory.get_all_products()

        categories = sorted(set(
            product["category"] for product in products
        ))

        category_options = ["All Categories"] + categories

        self.category_filter.configure(
            values=category_options
        )

        if self.category_var.get() not in category_options:
            self.category_var.set("All Categories")

   
    def load_products(self):

        # Clear old rows
        for widget in self.products_table.winfo_children():
            widget.destroy()

        products = self.inventory.get_all_products()

        search_text = self.search_var.get().strip().lower()
        selected_category = self.category_var.get()

        filtered_products = []

        for product in products:

            searchable_text = (
                product["name"] + " " +
                product["category"] + " " +
                product["product_type"]
            ).lower()

            product_category = product["category"]

            matches_search = search_text in searchable_text

            matches_category = (
                selected_category == "All Categories"
                or product_category == selected_category
            )

            if matches_search and matches_category:
                filtered_products.append(product)
                

         # Sort products
        sort_option = self.sort_var.get()

        if sort_option == "Name (A-Z)":
            filtered_products.sort(
                key=lambda p: p["name"].lower()
            )

        elif sort_option == "Name (Z-A)":
            filtered_products.sort(
                key=lambda p: p["name"].lower(),
                reverse=True
            )

        elif sort_option == "Price (Low-High)":
            filtered_products.sort(
                key=lambda p: p["price"]
            )

        elif sort_option == "Price (High-Low)":
            filtered_products.sort(
                key=lambda p: p["price"],
                reverse=True
            )

        elif sort_option == "Quantity (Low-High)":
            filtered_products.sort(
                key=lambda p: p["quantity"]
            )

        elif sort_option == "Quantity (High-Low)":
            filtered_products.sort(
                key=lambda p: p["quantity"],
                reverse=True
            )

        if not filtered_products:

            ctk.CTkLabel(
                self.products_table,
                text="No products found.",
                font=("Arial", 16, "bold"),
                text_color="gray"
            ).pack(pady=40)

            ctk.CTkLabel(
                self.products_table,
                text="Try changing your search or category filter.",
                font=("Arial", 12),
                text_color="gray"
            ).pack(pady=(0, 30))

            return

        for product in filtered_products:

            row = ctk.CTkFrame(
                self.products_table,
                fg_color=("gray90", "gray17"),
                corner_radius=8
            )

            row.pack(fill="x", padx=5, pady=3)

            values = [
                product["product_id"],
                product["name"],
                product["category"],
                product["product_type"],
                f"${product['price']:,.2f}",
                product["quantity"],
                product["expiry_date"] or "-",
                product["supplier_name"] or "-"
            ]

            for column, value in enumerate(values):

                row.grid_columnconfigure(column, weight=1)

                ctk.CTkLabel(
                    row,
                    text=str(value),
                    font=("Arial", 12)
                ).grid(
                    row=0,
                    column=column,
                    padx=5,
                    pady=12,
                    sticky="ew"
                )

            # Actions Buttons
            if (
                PermissionManager.has_permission(
                    self.current_user, "edit_products"
                )
                or PermissionManager.has_permission(
                    self.current_user, "delete_products"
                )
            ):

                actions_frame = ctk.CTkFrame(
                    row,
                    fg_color="transparent"
                )

                actions_frame.grid(
                    row=0,
                    column=8,
                    padx=5,
                    pady=5
                )

                # Edit Button
                if PermissionManager.has_permission(
                    self.current_user, "edit_products"
                ):

                    edit_button = ctk.CTkButton(
                        actions_frame,
                        text="Edit",
                        width=55,
                        height=28,
                        fg_color="#2980B9",
                        hover_color="#1F618D",
                        command=lambda p=product: self.show_edit_product(p)
                    )

                    edit_button.pack(side="left", padx=3)

                # Delete Button
                if PermissionManager.has_permission(
                    self.current_user, "delete_products"
                ):

                    delete_button = ctk.CTkButton(
                        actions_frame,
                        text="Delete",
                        width=65,
                        height=28,
                        fg_color="#C0392B",
                        hover_color="#922B21",
                        command=lambda pid=product["product_id"]: self.delete_product(pid)
                    )

                    delete_button.pack(side="left", padx=3)

    def create_stat_card(self, parent, title, value, column):

        card = ctk.CTkFrame(
            parent,
            corner_radius=15,
            height=120,
            border_width=1,
            border_color=("gray80", "gray25"),
            fg_color=("gray98", "#252525")
        )

        card.grid(
            row=0,
            column=column,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 15),
            text_color=("gray40", "gray70")
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 26, "bold"),
            text_color=("#2563EB", "#60A5FA")
        ).pack(
            anchor="w",
            padx=20
        )

    def show_add_product(self):

        window = ctk.CTkToplevel(self)
        window.title("Add New Product")
        window.geometry("450x750")
        window.resizable(False, False)

        window.transient(self.winfo_toplevel())
        window.grab_set()

        # Title
        ctk.CTkLabel(
            window,
            text="Add New Product",
            font=("Arial", 24, "bold")
        ).pack(pady=(25, 20))

        form = ctk.CTkFrame(window, fg_color="transparent")
        form.pack(fill="both", expand=True, padx=30)

        # Product Name
        ctk.CTkLabel(form, text="Product Name").pack(anchor="w")

        name_entry = ctk.CTkEntry(
            form,
            placeholder_text="Enter product name",
            height=38
        )
        name_entry.pack(fill="x", pady=(5, 15))

        # Category
        ctk.CTkLabel(form, text="Category").pack(anchor="w")

        category_entry = ctk.CTkEntry(
            form,
            placeholder_text="Enter category",
            height=38
        )
        category_entry.pack(fill="x", pady=(5, 15))

        # Price
        ctk.CTkLabel(form, text="Price").pack(anchor="w")

        price_entry = ctk.CTkEntry(
            form,
            placeholder_text="Enter price",
            height=38
        )
        price_entry.pack(fill="x", pady=(5, 15))

        # Quantity
        ctk.CTkLabel(form, text="Quantity").pack(anchor="w")

        quantity_entry = ctk.CTkEntry(
            form,
            placeholder_text="Enter quantity",
            height=38
        )
        quantity_entry.pack(fill="x", pady=(5, 15))


        # Supplier
        ctk.CTkLabel(form, text="Supplier").pack(anchor="w")

        suppliers = self.supplier_manager.get_all_suppliers()

        self.supplier_options = {
            f"{supplier['name']} (ID: {supplier['supplier_id']})":
            supplier["supplier_id"]
            for supplier in suppliers
        }

        supplier_values = list(self.supplier_options.keys())

        supplier_var = ctk.StringVar(
            value=supplier_values[0] if supplier_values else "No Suppliers Available"
        )

        supplier_menu = ctk.CTkOptionMenu(
            form,
            values=supplier_values if supplier_values else ["No Suppliers Available"],
            variable=supplier_var
        )

        supplier_menu.pack(fill="x", pady=(5, 15))


        # Product Type
        ctk.CTkLabel(form, text="Product Type").pack(anchor="w")

        type_var = ctk.StringVar(value="Regular")

        type_menu = ctk.CTkOptionMenu(
            form,
            values=["Regular", "Perishable"],
            variable=type_var
        )
        type_menu.pack(fill="x", pady=(5, 15))

        # Expiry Date
        expiry_label = ctk.CTkLabel(
            form,
            text="Expiry Date (YYYY-MM-DD)"
        )

        expiry_entry = ctk.CTkEntry(
            form,
            placeholder_text="2027-12-31",
            height=38
        )

        def update_expiry_field(selected_type):

            if selected_type == "Perishable":
                expiry_label.pack(anchor="w")
                expiry_entry.pack(fill="x", pady=(5, 15))
            else:
                expiry_label.pack_forget()
                expiry_entry.pack_forget()

        type_menu.configure(command=update_expiry_field)

        # Save Product
        def save_product():

            try:
                name = name_entry.get().strip()
                category = category_entry.get().strip()
                price = float(price_entry.get())
                quantity = int(quantity_entry.get())
                product_type = type_var.get()
                selected_supplier = supplier_var.get()
                supplier_id = self.supplier_options.get(selected_supplier)

                if product_type == "Regular":

                    product = RegularProduct(
                        name,
                        price,
                        quantity,
                        category
                    )

                else:

                    expiry_date = expiry_entry.get().strip()

                    product = PerishableProduct(
                        name,
                        price,
                        quantity,
                        category,
                        expiry_date
                    )

                self.inventory.add_product(
                    product,
                    self.current_user,
                    supplier_id
                )

                messagebox.showinfo(
                    "Success",
                    "Product added successfully!"
                )

                window.destroy()

                self.refresh_products_view()

            except (ValueError, TypeError, PermissionError) as error:

                messagebox.showerror(
                    "Error",
                    str(error)
                )

        ctk.CTkButton(
            form,
            text="Save Product",
            height=42,
            font=("Arial", 14, "bold"),
            command=save_product
        ).pack(fill="x", pady=(20, 10))


    def show_edit_product(self, product):

        window = ctk.CTkToplevel(self)
        window.title("Edit Product")
        window.geometry("450x550")
        window.resizable(False, False)

        window.transient(self.winfo_toplevel())
        window.grab_set()

        # Title
        ctk.CTkLabel(
            window,
            text="Edit Product",
            font=("Arial", 24, "bold")
        ).pack(pady=(25, 20))

        form = ctk.CTkFrame(
            window,
            fg_color="transparent"
        )
        form.pack(fill="both", expand=True, padx=30)

        # Product Name
        ctk.CTkLabel(form, text="Product Name").pack(anchor="w")

        name_entry = ctk.CTkEntry(
            form,
            height=38
        )
        name_entry.pack(fill="x", pady=(5, 15))
        name_entry.insert(0, product["name"])

        # Category
        ctk.CTkLabel(form, text="Category").pack(anchor="w")

        category_entry = ctk.CTkEntry(
            form,
            height=38
        )
        category_entry.pack(fill="x", pady=(5, 15))
        category_entry.insert(0, product["category"])

        # Price
        ctk.CTkLabel(form, text="Price").pack(anchor="w")

        price_entry = ctk.CTkEntry(
            form,
            height=38
        )
        price_entry.pack(fill="x", pady=(5, 15))
        price_entry.insert(0, str(product["price"]))

        # Quantity
        ctk.CTkLabel(form, text="Quantity").pack(anchor="w")

        quantity_entry = ctk.CTkEntry(
            form,
            height=38
        )
        quantity_entry.pack(fill="x", pady=(5, 15))
        quantity_entry.insert(0, str(product["quantity"]))


        # Supplier
        ctk.CTkLabel(form, text="Supplier").pack(anchor="w")

        suppliers = self.supplier_manager.get_all_suppliers()

        supplier_options = {
            "No Supplier": None
        }

        for supplier in suppliers:
            display_name = (
                f"{supplier['name']} (ID: {supplier['supplier_id']})"
            )
            supplier_options[display_name] = supplier["supplier_id"]

        supplier_values = list(supplier_options.keys())

        current_supplier = next(
            (
                name for name, supplier_id in supplier_options.items()
                if supplier_id == product["supplier_id"]
            ),
            "No Supplier"
        )

        supplier_var = ctk.StringVar(value=current_supplier)

        supplier_menu = ctk.CTkOptionMenu(
            form,
            values=supplier_values if supplier_values else ["No Suppliers Available"],
            variable=supplier_var
        )

        supplier_menu.pack(fill="x", pady=(5, 15))


        # Save Changes
        def save_changes():

            try:

                name = name_entry.get().strip()
                category = category_entry.get().strip()
                price = float(price_entry.get())
                quantity = int(quantity_entry.get())
                selected_supplier = supplier_var.get()
                supplier_id = supplier_options[selected_supplier]

                self.inventory.update_product(
                    product["product_id"],
                    name,
                    price,
                    quantity,
                    category,
                    self.current_user,
                    supplier_id
                )

                messagebox.showinfo(
                    "Success",
                    "Product updated successfully!"
                )

                window.destroy()

                self.refresh_products_view()

            except (ValueError, TypeError, PermissionError) as error:

                messagebox.showerror(
                    "Error",
                    str(error)
                )

        ctk.CTkButton(
            form,
            text="Save Changes",
            height=42,
            font=("Arial", 14, "bold"),
            command=save_changes
        ).pack(fill="x", pady=(20, 10))
        
    def refresh_products_view(self):

        # Refresh statistics
       # self.stats_frame.destroy()
        self.refresh_statistics()
        self.update_category_filter()
        self.load_products()

        # Refresh category filter
        products = self.inventory.get_all_products()

        categories = sorted(set(
            product["category"] for product in products
        ))

        category_options = ["All Categories"] + categories

        self.category_filter.configure(values=category_options)

        if self.category_var.get() not in category_options:
            self.category_var.set("All Categories")

        # Refresh products table
        self.load_products()

    def delete_product(self, product_id):

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this product?"
        )

        if not confirm:
            return

        try:

            self.inventory.delete_product(
                product_id,
                self.current_user
            )

            messagebox.showinfo(
                "Success",
                "Product deleted successfully!"
            )

            self.refresh_products_view()

        except (ValueError, TypeError, PermissionError, Exception) as error:

            messagebox.showerror(
                "Error",
                str(error)
            )