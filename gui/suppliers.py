import customtkinter as ctk
from models.supplier import Supplier
from tkinter import messagebox
from tkinter import messagebox

class SuppliersFrame(ctk.CTkFrame):

    def __init__(self, parent, supplier_manager, current_user):
        super().__init__(parent, fg_color="transparent")

        self.supplier_manager = supplier_manager
        self.current_user = current_user

        self.create_header()
        self.create_suppliers_table()


    def create_header(self):

        header_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        header_frame.pack(
            fill="x",
            padx=25,
            pady=25
        )

        title = ctk.CTkLabel(
            header_frame,
            text="Suppliers Management",
            font=("Arial", 28, "bold")
        )

        title.pack(side="left")

        add_button = ctk.CTkButton(
            header_frame,
            text="+ Add Supplier",
            height=40,
            font=("Arial", 14, "bold"),
            command=self.show_add_supplier
        )

        add_button.pack(side="right")

    def show_add_supplier(self):

        window = ctk.CTkToplevel(self)

        window.title("Add Supplier")
        window.geometry("450x550")
        window.resizable(False, False)

        window.transient(self.winfo_toplevel())
        window.grab_set()

        title = ctk.CTkLabel(
            window,
            text="Add New Supplier",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=25)

        # Supplier Name
        name_label = ctk.CTkLabel(window, text="Supplier Name")
        name_label.pack(anchor="w", padx=40)

        name_entry = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Enter supplier name"
        )
        name_entry.pack(padx=40, pady=(5, 15))

        # Phone
        phone_label = ctk.CTkLabel(window, text="Phone")
        phone_label.pack(anchor="w", padx=40)

        phone_entry = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Enter phone number"
        )
        phone_entry.pack(padx=40, pady=(5, 15))

        # Email
        email_label = ctk.CTkLabel(window, text="Email")
        email_label.pack(anchor="w", padx=40)

        email_entry = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Enter email address"
        )
        email_entry.pack(padx=40, pady=(5, 15))

        # Address
        address_label = ctk.CTkLabel(window, text="Address")
        address_label.pack(anchor="w", padx=40)

        address_entry = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Enter address"
        )
        address_entry.pack(padx=40, pady=(5, 20))

        # Buttons
        buttons_frame = ctk.CTkFrame(
            window,
            fg_color="transparent"
        )
        buttons_frame.pack(pady=15)

        save_button = ctk.CTkButton(
            buttons_frame,
            text="Save Supplier",
            width=150,
            command=lambda: self.save_supplier(
                name_entry.get(),
                phone_entry.get(),
                email_entry.get(),
                address_entry.get(),
                window
            )
        )
        save_button.pack(side="left", padx=10)

        cancel_button = ctk.CTkButton(
            buttons_frame,
            text="Cancel",
            width=100,
            fg_color="gray",
            command=window.destroy
        )
        cancel_button.pack(side="left", padx=10)

    def save_supplier(self, name, phone, email, address, window):

        try:
            supplier = Supplier(
                name=name,
                phone=phone,
                email=email,
                address=address
            )

            self.supplier_manager.add_supplier(
                supplier,
                self.current_user
            )

            messagebox.showinfo(
                "Success",
                "Supplier added successfully!"
            )

            window.destroy()
            self.load_suppliers()

        except (ValueError, TypeError, PermissionError, RuntimeError) as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    def create_suppliers_table(self):

        table_frame = ctk.CTkFrame(self)

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        title = ctk.CTkLabel(
            table_frame,
            text="Suppliers List",
            font=("Arial", 20, "bold")
        )

        title.pack(anchor="w", padx=15, pady=15)

        # Search Suppliers
        self.search_entry = ctk.CTkEntry(
            table_frame,
            placeholder_text="Search by name, phone or email...",
            width=350,
            height=38
        )

        self.search_entry.pack(
            anchor="w",
            padx=15,
            pady=10
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.load_suppliers()
        )

        # Table Headers
        headers_frame = ctk.CTkFrame(
            table_frame,
            fg_color="transparent"
        )

        headers_frame.pack(fill="x", padx=10)

        headers = ["ID", "Name", "Phone", "Email", "Address"]

        for column, header in enumerate(headers):

            label = ctk.CTkLabel(
                headers_frame,
                text=header,
                font=("Arial", 14, "bold")
            )

            label.grid(
                row=0,
                column=column,
                padx=10,
                pady=10,
                sticky="ew"
            )

            headers_frame.grid_columnconfigure(
                column,
                weight=1
            )

        # Table Rows
        self.suppliers_rows = ctk.CTkScrollableFrame(
            table_frame
        )

        self.suppliers_rows.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.load_suppliers()

   
    def load_suppliers(self):

        # Clear old rows
        for widget in self.suppliers_rows.winfo_children():
            widget.destroy()

        suppliers = self.supplier_manager.get_all_suppliers()

        search_text = self.search_entry.get().strip().lower()

        if search_text:
            suppliers = [
                supplier for supplier in suppliers
                if search_text in str(supplier["name"]).lower()
                or search_text in str(supplier["phone"] or "").lower()
                or search_text in str(supplier["email"] or "").lower()
            ]

        for row, supplier in enumerate(suppliers):

            values = [
                supplier["supplier_id"],
                supplier["name"],
                supplier["phone"],
                supplier["email"],
                supplier["address"]
            ]

            for column, value in enumerate(values):

                label = ctk.CTkLabel(
                    self.suppliers_rows,
                    text=str(value) if value else "-",
                    anchor="center"
                )

                label.grid(
                    row=row,
                    column=column,
                    padx=10,
                    pady=12,
                    sticky="ew"
                )

                self.suppliers_rows.grid_columnconfigure(
                    column,
                    weight=1
                )

            # Edit Button
            edit_button = ctk.CTkButton(
                self.suppliers_rows,
                text="Edit",
                width=70,
                command=lambda s=supplier: self.show_edit_supplier(s)
            )
            edit_button.grid(
                row=row,
                column=5,
                padx=5,
                pady=8
            )

            # Delete Button
            delete_button = ctk.CTkButton(
                self.suppliers_rows,
                text="Delete",
                width=70,
                fg_color="#C0392B",
                hover_color="#922B21",
                command=lambda s=supplier: self.delete_supplier(s)
            )
            delete_button.grid(
                row=row,
                column=6,
                padx=5,
                pady=8
            )

    
    def delete_supplier(self, supplier):

        supplier_id = supplier["supplier_id"]
        supplier_name = supplier["name"]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete '{supplier_name}'?"
        )

        if not confirm:
            return

        try:
            self.supplier_manager.delete_supplier(
                supplier_id,
                self.current_user
            )

            messagebox.showinfo(
                "Success",
                "Supplier deleted successfully!"
            )

            self.load_suppliers()

        except (ValueError, TypeError, PermissionError, RuntimeError) as error:
            messagebox.showerror("Error", str(error))

   
    def show_edit_supplier(self, supplier):

        window = ctk.CTkToplevel(self)
        window.title("Edit Supplier")
        window.geometry("450x550")
        window.resizable(False, False)
        window.transient(self.winfo_toplevel())
        window.grab_set()

        title = ctk.CTkLabel(
            window,
            text="Edit Supplier",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=20)

        # Supplier Name
        name_entry = ctk.CTkEntry(
            window,
            placeholder_text="Supplier Name",
            width=320
        )
        name_entry.pack(pady=10)
        name_entry.insert(0, supplier["name"])

        # Phone
        phone_entry = ctk.CTkEntry(
            window,
            placeholder_text="Phone",
            width=320
        )
        phone_entry.pack(pady=10)
        phone_entry.insert(0, supplier["phone"] or "")

        # Email
        email_entry = ctk.CTkEntry(
            window,
            placeholder_text="Email",
            width=320
        )
        email_entry.pack(pady=10)
        email_entry.insert(0, supplier["email"] or "")

        # Address
        address_entry = ctk.CTkEntry(
            window,
            placeholder_text="Address",
            width=320
        )
        address_entry.pack(pady=10)
        address_entry.insert(0, supplier["address"] or "")

        save_button = ctk.CTkButton(
            window,
            text="Save Changes",
            width=320,
            command=lambda: self.update_supplier(
                supplier["supplier_id"],
                name_entry.get(),
                phone_entry.get(),
                email_entry.get(),
                address_entry.get(),
                window
            )
        )
        save_button.pack(pady=20)

        cancel_button = ctk.CTkButton(
            window,
            text="Cancel",
            width=320,
            fg_color="gray",
            command=window.destroy
        )
        cancel_button.pack(pady=5)


    
    def update_supplier(
        self,
        supplier_id,
        name,
        phone,
        email,
        address,
        window
    ):

        try:
            self.supplier_manager.update_supplier(
                supplier_id,
                name,
                phone,
                email,
                address,
                self.current_user
            )

            messagebox.showinfo(
                "Success",
                "Supplier updated successfully!"
            )

            window.destroy()
            self.load_suppliers()

        except (ValueError, TypeError, PermissionError, RuntimeError) as error:
            messagebox.showerror("Error", str(error))

