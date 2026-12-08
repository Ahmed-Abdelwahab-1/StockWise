import customtkinter as ctk


class SalesFrame(ctk.CTkFrame):

    def __init__(self, parent, sales_manager, inventory_manager, current_user):
        super().__init__(parent, fg_color="transparent")

        self.sales_manager = sales_manager
        self.inventory_manager = inventory_manager
        self.current_user = current_user

        self.current_sale = self.sales_manager.create_sale()

        self.create_header()
        self.create_product_selection()
        self.create_cart_table()
        self.create_sales_history()

    def create_header(self):

        header = ctk.CTkLabel(
            self,
            text="Sales Management",
            font=("Arial", 28, "bold")
        )

        header.pack(anchor="w", padx=20, pady=20)

    def create_product_selection(self):

        selection_frame = ctk.CTkFrame(self)

        selection_frame.pack(fill="x", padx=20, pady=10)

        title = ctk.CTkLabel(
            selection_frame,
            text="Select Product",
            font=("Arial", 18, "bold")
        )
        title.pack(anchor="w", padx=15, pady=10)

        self.product_options = {}

        self.product_menu = ctk.CTkOptionMenu(
            selection_frame,
            values=["No Products Available"]
        )

        self.product_menu.pack(side="left", padx=15, pady=10)

        self.quantity_entry = ctk.CTkEntry(
            selection_frame,
            placeholder_text="Quantity",
            width=120
        )
        self.quantity_entry.pack(side="left", padx=10, pady=10)

        self.add_button = ctk.CTkButton(
            selection_frame,
            text="Add to Cart",
            command=self.add_to_cart
        )
        self.add_button.pack(side="left", padx=10, pady=10)

        self.refresh_product_options()

    def add_to_cart(self):

        product_name = self.product_menu.get()

        if product_name not in self.product_options:
            return

        product_id = self.product_options[product_name]

        try:
            quantity = int(self.quantity_entry.get())

            self.sales_manager.add_item_to_sale(
                self.current_sale,
                product_id,
                quantity
            )

            self.quantity_entry.delete(0, "end")
            self.refresh_cart()

        except (ValueError, TypeError) as error:
            from tkinter import messagebox
            messagebox.showerror("Error", str(error))


    def create_cart_table(self):

        cart_frame = ctk.CTkFrame(self)

        cart_frame.pack(fill="both", expand=True, padx=20, pady=10)

        title = ctk.CTkLabel(
            cart_frame,
            text="Shopping Cart",
            font=("Arial", 20, "bold")
        )
        title.pack(anchor="w", padx=15, pady=15)

        headers_frame = ctk.CTkFrame(cart_frame, fg_color="transparent")
        headers_frame.pack(fill="x", padx=10)

        headers = ["Product", "Quantity", "Unit Price", "Subtotal", "Action"]

        for column, header in enumerate(headers):
            label = ctk.CTkLabel(
                headers_frame,
                text=header,
                font=("Arial", 14, "bold")
            )
            label.grid(row=0, column=column, padx=20, pady=10, sticky="ew")
            headers_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="cart_columns"
            )

        self.cart_rows = ctk.CTkScrollableFrame(cart_frame)
        self.cart_rows.pack(fill="both", expand=True, padx=10, pady=10)

        self.total_label = ctk.CTkLabel(
            cart_frame,
            text="Total: 0.00 EGP",
            font=("Arial", 20, "bold")
        )
        self.total_label.pack(anchor="e", padx=20, pady=15)

        self.complete_button = ctk.CTkButton(
            cart_frame,
            text="Complete Sale",
            height=40,
            font=("Arial", 15, "bold"),
            command=self.complete_sale
        )

        self.complete_button.pack(
            anchor="e",
            padx=20,
            pady=10
        )

        self.refresh_cart()


    def refresh_cart(self):

        for widget in self.cart_rows.winfo_children():
            widget.destroy()

        # Configure table columns
        for column in range(5):
            self.cart_rows.grid_columnconfigure(
                column,
                weight=1,
                uniform="cart_columns"
            )

        for row, item in enumerate(self.current_sale.items):

            # Product Name
            name_label = ctk.CTkLabel(
                self.cart_rows,
                text=item.product_name
            )
            name_label.grid(row=row, column=0, padx=15, pady=10)

            # Quantity Controls
            quantity_frame = ctk.CTkFrame(
                self.cart_rows,
                fg_color="transparent"
            )
            quantity_frame.grid(row=row, column=1, padx=10, pady=10)

            minus_button = ctk.CTkButton(
                quantity_frame,
                text="-",
                width=30,
                command=lambda pid=item.product_id, q=item.quantity:
                    self.change_quantity(pid, q - 1)
            )
            minus_button.pack(side="left", padx=5)

            quantity_label = ctk.CTkLabel(
                quantity_frame,
                text=str(item.quantity),
                width=30
            )
            quantity_label.pack(side="left", padx=5)

            plus_button = ctk.CTkButton(
                quantity_frame,
                text="+",
                width=30,
                command=lambda pid=item.product_id, q=item.quantity:
                    self.change_quantity(pid, q + 1)
            )
            plus_button.pack(side="left", padx=5)

            # Unit Price
            price_label = ctk.CTkLabel(
                self.cart_rows,
                text=f"{item.unit_price:.2f}"
            )
            price_label.grid(row=row, column=2, padx=15, pady=10)

            # Subtotal
            subtotal_label = ctk.CTkLabel(
                self.cart_rows,
                text=f"{item.subtotal:.2f}"
            )
            subtotal_label.grid(row=row, column=3, padx=15, pady=10)

            # Remove Button
            remove_button = ctk.CTkButton(
                self.cart_rows,
                text="Remove",
                width=80,
                fg_color="#C0392B",
                hover_color="#922B21",
                command=lambda pid=item.product_id:
                    self.remove_from_cart(pid)
            )
            remove_button.grid(row=row, column=4, padx=10, pady=10)

        self.total_label.configure(
            text=f"Total: {self.current_sale.total_amount:.2f} EGP"
        )
        
    def complete_sale(self):

        from tkinter import messagebox

        if not self.current_sale.items:
            messagebox.showwarning(
                "Empty Cart",
                "Please add products before completing the sale."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Sale",
            f"Complete sale with total {self.current_sale.total_amount:.2f} EGP?"
        )

        if not confirm:
            return

        try:
            sale_id = self.sales_manager.complete_sale(
                self.current_sale,
                self.current_user
            )

            messagebox.showinfo(
                "Success",
                f"Sale completed successfully!\nSale ID: {sale_id}"
            )

            self.current_sale = self.sales_manager.create_sale()

            self.refresh_cart()
            self.refresh_product_options()
            self.load_sales_history()

        except (ValueError, TypeError, PermissionError, RuntimeError) as error:
            messagebox.showerror("Sale Error", str(error))

    def create_sales_history(self):

        history_frame = ctk.CTkFrame(self, height=280)

        history_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        history_frame.pack_propagate(False)

        title = ctk.CTkLabel(
            history_frame,
            text="Sales History",
            font=("Arial", 20, "bold")
        )
        title.pack(anchor="w", padx=15, pady=10)

        self.history_headers = ctk.CTkFrame(
            history_frame,
            fg_color="transparent",
            height=40
        )
        self.history_headers.pack(fill="x", padx=10)

        headers = ["Sale ID", "Sale Date", "Employee ID", "Total Amount"]

        for column, header in enumerate(headers):

            label = ctk.CTkLabel(
                self.history_headers,
                text=header,
                font=("Arial", 14, "bold")
            )

            label.grid(
                row=0,
                column=column,
                padx=10,
                pady=5,
                sticky="ew"
            )

            self.history_headers.grid_columnconfigure(column, weight=1)

        self.history_rows = ctk.CTkScrollableFrame(
            history_frame,
            height=150
        )

        self.history_rows.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

        self.load_sales_history()

    def load_sales_history(self):

        for widget in self.history_rows.winfo_children():
            widget.destroy()

        sales = self.sales_manager.get_sales_history(self.current_user)
        # print("Current User:", self.current_user.username)
        # print("User Role:", self.current_user.role)
        # print("Sales Count:", len(sales))
        # print("Sales Data:", [dict(sale) for sale in sales])

        for row, sale in enumerate(sales):

            values = [
                sale["sale_id"],
                sale["sale_date"],
                sale["employee_id"],
                f'{sale["total_amount"]:.2f} EGP'
            ]

            for column, value in enumerate(values):

                label = ctk.CTkLabel(
                    self.history_rows,
                    text=str(value)
                )

                label.grid(
                    row=row,
                    column=column,
                    padx=15,
                    pady=10,
                    sticky="ew"
                )

                self.history_rows.grid_columnconfigure(
                    column,
                    weight=1
                ) 

    def remove_from_cart(self, product_id):

        removed = self.current_sale.remove_item(product_id)

        if removed:
            self.refresh_cart() 

    def change_quantity(self, product_id, new_quantity):

        try:
            product = self.inventory_manager.get_product_by_id(product_id)

            if new_quantity > product["quantity"]:
                from tkinter import messagebox

                messagebox.showwarning(
                    "Insufficient Stock",
                    f"Available quantity: {product['quantity']}"
                )
                return

            self.current_sale.update_item_quantity(
                product_id,
                new_quantity
            )

            self.refresh_cart()

        except (ValueError, TypeError) as error:
            from tkinter import messagebox

            messagebox.showerror("Error", str(error))

    def refresh_product_options(self):

        products = self.inventory_manager.get_all_products()

        self.product_options = {}

        for product in products:

            if product["quantity"] <= 0:
                continue

            display_name = (
                f"{product['name']} "
                f"(Stock: {product['quantity']}) "
                f"(ID: {product['product_id']})"
            )

            self.product_options[display_name] = product["product_id"]

        options = list(self.product_options.keys())

        if options:
            self.product_menu.configure(values=options)
            self.product_menu.set(options[0])
            self.add_button.configure(state="normal")

        else:
            self.product_menu.configure(values=["No Products Available"])
            self.product_menu.set("No Products Available")
            self.add_button.configure(state="disabled")