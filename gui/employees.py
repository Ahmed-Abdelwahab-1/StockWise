
import customtkinter as ctk


class EmployeesFrame(ctk.CTkFrame):

    def __init__(self, parent, auth_manager, current_user):
        super().__init__(parent, fg_color="transparent")

        self.auth_manager = auth_manager
        self.current_user = current_user

        self.create_header()
        self.create_employees_list()

    def create_header(self):

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=25, pady=(25, 15))

        title = ctk.CTkLabel(
            header,
            text="Employee Management",
            font=("Arial", 26, "bold")
        )
        title.pack(side="left")

        add_button = ctk.CTkButton(
            header,
            text="+ Add Employee",
            width=140,
            height=38,
            command=self.show_add_employee
        )
        add_button.pack(side="right")

    def create_employees_list(self):

        self.list_frame = ctk.CTkFrame(self)
        self.list_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        columns = ["ID", "Full Name", "Username", "Role"]

        for col, text in enumerate(columns):
            label = ctk.CTkLabel(
                self.list_frame,
                text=text,
                font=("Arial", 14, "bold")
            )
            label.grid(
                row=0,
                column=col,
                padx=20,
                pady=15,
                sticky="w"
            )

        self.load_employees()

    def load_employees(self):

        employees = self.auth_manager.get_all_employees(
            self.current_user
        )

        for row_index, employee in enumerate(employees, start=1):

            values = [
                employee["user_id"],
                employee["full_name"],
                employee["username"],
                employee["role"].capitalize()
            ]

            for col, value in enumerate(values):
                label = ctk.CTkLabel(
                    self.list_frame,
                    text=str(value),
                    font=("Arial", 13)
                )
                label.grid(
                    row=row_index,
                    column=col,
                    padx=20,
                    pady=12,
                    sticky="w"
                )

    
    def show_add_employee(self):

        self.add_window = ctk.CTkToplevel(self)

        self.add_window.title("Add New Employee")
        self.add_window.geometry("450x550")
        self.add_window.resizable(False, False)

        self.add_window.transient(self.winfo_toplevel())
        self.add_window.grab_set()

        # Title
        title = ctk.CTkLabel(
            self.add_window,
            text="Add New Employee",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=(25, 20))

        # Full Name
        self.full_name_entry = ctk.CTkEntry(
            self.add_window,
            placeholder_text="Full Name",
            width=330,
            height=40
        )
        self.full_name_entry.pack(pady=10)

        # Username
        self.username_entry = ctk.CTkEntry(
            self.add_window,
            placeholder_text="Username",
            width=330,
            height=40
        )
        self.username_entry.pack(pady=10)

        # Password
        self.password_entry = ctk.CTkEntry(
            self.add_window,
            placeholder_text="Password",
            show="*",
            width=330,
            height=40
        )
        self.password_entry.pack(pady=10)

        # Confirm Password
        self.confirm_password_entry = ctk.CTkEntry(
            self.add_window,
            placeholder_text="Confirm Password",
            show="*",
            width=330,
            height=40
        )
        self.confirm_password_entry.pack(pady=10)

        # Message
        self.form_message = ctk.CTkLabel(
            self.add_window,
            text="",
            text_color="red"
        )
        self.form_message.pack(pady=8)

        # Create Button
        create_button = ctk.CTkButton(
            self.add_window,
            text="Create Employee",
            width=200,
            height=40,
            command=self.create_employee
        )
        create_button.pack(pady=10)

        # Cancel Button
        cancel_button = ctk.CTkButton(
            self.add_window,
            text="Cancel",
            width=200,
            height=35,
            fg_color="gray",
            hover_color="darkgray",
            command=self.add_window.destroy
        )
        cancel_button.pack(pady=5)

    
    def create_employee(self):

        full_name = self.full_name_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        # Validate empty fields
        if not full_name or not username or not password or not confirm_password:
            self.form_message.configure(
                text="All fields are required.",
                text_color="red"
            )
            return

        # Validate password confirmation
        if password != confirm_password:
            self.form_message.configure(
                text="Passwords do not match.",
                text_color="red"
            )
            return

        try:

            self.auth_manager.create_employee(
                current_user=self.current_user,
                full_name=full_name,
                username=username,
                password=password
            )

            self.form_message.configure(
                text="Employee created successfully!",
                text_color="green"
            )

            self.load_employees()

            self.after(1000, self.add_window.destroy)

        except (ValueError, TypeError, PermissionError, RuntimeError) as error:

            self.form_message.configure(
                text=str(error),
                text_color="red"
            )


