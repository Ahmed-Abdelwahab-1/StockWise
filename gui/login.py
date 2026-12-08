
import customtkinter as ctk


class LoginFrame(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        auth_manager,
        on_login_success,
        first_run=False
    ):
        super().__init__(
            parent,
            corner_radius=0,
            fg_color=("#F3F6FB", "#10141D")
        )

        self.auth_manager = auth_manager
        self.on_login_success = on_login_success
        self.first_run = first_run
        self.password_visible = False

        self.create_widgets()

    # ---------------- UI ----------------

    def create_widgets(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        card = ctk.CTkFrame(
            self,
            width=430,
            corner_radius=18,
            fg_color=("#FFFFFF", "#1A2230"),
            border_width=1,
            border_color=("#E1E7F0", "#29364A")
        )

        card.grid(
            row=0,
            column=0,
            padx=20,
            pady=30
        )

        card.grid_columnconfigure(0, weight=1)

        # Logo
        ctk.CTkLabel(
            card,
            text="StockWise",
            font=("Arial", 32, "bold"),
            text_color=("#1769AA", "#4DA3FF")
        ).grid(
            row=0,
            column=0,
            padx=40,
            pady=(35, 5)
        )

        ctk.CTkLabel(
            card,
            text="INVENTORY MANAGEMENT SYSTEM",
            font=("Arial", 10, "bold"),
            text_color=("gray50", "gray65")
        ).grid(
            row=1,
            column=0,
            pady=(0, 25)
        )

        # Heading
        heading = (
            "Create Administrator Account"
            if self.first_run
            else "Welcome Back"
        )

        subtitle = (
            "Set up your first StockWise administrator"
            if self.first_run
            else "Sign in to continue to your workspace"
        )

        ctk.CTkLabel(
            card,
            text=heading,
            font=("Arial", 21, "bold"),
            text_color=("gray15", "white")
        ).grid(
            row=2,
            column=0,
            padx=30,
            pady=(0, 5)
        )

        ctk.CTkLabel(
            card,
            text=subtitle,
            font=("Arial", 12),
            text_color=("gray50", "gray65")
        ).grid(
            row=3,
            column=0,
            padx=25,
            pady=(0, 25)
        )

        row = 4

        # Full name - first setup only
        if self.first_run:

            self.create_label(card, "Full Name", row)

            self.full_name_entry = ctk.CTkEntry(
                card,
                height=42,
                placeholder_text="Enter your full name"
            )

            self.full_name_entry.grid(
                row=row + 1,
                column=0,
                padx=35,
                pady=(5, 15),
                sticky="ew"
            )

            row += 2

        # Username
        self.create_label(card, "Username", row)

        self.username_entry = ctk.CTkEntry(
            card,
            height=42,
            placeholder_text="Enter your username"
        )

        self.username_entry.grid(
            row=row + 1,
            column=0,
            padx=35,
            pady=(5, 15),
            sticky="ew"
        )

        row += 2

        # Password
        self.create_label(card, "Password", row)

        password_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        password_frame.grid(
            row=row + 1,
            column=0,
            padx=35,
            pady=(5, 10),
            sticky="ew"
        )

        password_frame.grid_columnconfigure(0, weight=1)

        self.password_entry = ctk.CTkEntry(
            password_frame,
            height=42,
            placeholder_text="Enter your password",
            show="*"
        )

        self.password_entry.grid(
            row=0,
            column=0,
            sticky="ew"
        )

        self.show_password_button = ctk.CTkButton(
            password_frame,
            text="Show",
            width=60,
            height=42,
            fg_color="transparent",
            hover_color=("#E8EDF5", "#29364A"),
            text_color=("#1769AA", "#4DA3FF"),
            command=self.toggle_password
        )

        self.show_password_button.grid(
            row=0,
            column=1,
            padx=(8, 0)
        )

        # Error / status message
        self.message_label = ctk.CTkLabel(
            card,
            text="",
            font=("Arial", 12),
            text_color="#E05252",
            wraplength=340
        )

        self.message_label.grid(
            row=row + 2,
            column=0,
            padx=30,
            pady=(5, 5)
        )

        # Main button
        button_text = (
            "Create Admin Account"
            if self.first_run
            else "Login"
        )

        self.submit_button = ctk.CTkButton(
            card,
            text=button_text,
            height=45,
            corner_radius=10,
            font=("Arial", 14, "bold"),
            command=self.submit
        )

        self.submit_button.grid(
            row=row + 3,
            column=0,
            padx=35,
            pady=(10, 35),
            sticky="ew"
        )

        self.password_entry.bind(
            "<Return>",
            lambda event: self.submit()
        )

        if self.first_run:
            self.full_name_entry.focus()
        else:
            self.username_entry.focus()

    # ---------------- Helpers ----------------

    def create_label(self, parent, text, row):

        ctk.CTkLabel(
            parent,
            text=text,
            font=("Arial", 12, "bold"),
            anchor="w"
        ).grid(
            row=row,
            column=0,
            padx=35,
            sticky="ew"
        )

    def toggle_password(self):

        self.password_visible = not self.password_visible

        if self.password_visible:
            self.password_entry.configure(show="")
            self.show_password_button.configure(text="Hide")
        else:
            self.password_entry.configure(show="*")
            self.show_password_button.configure(text="Show")

    # ---------------- Authentication ----------------

    def submit(self):

        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            self.show_message(
                "Please enter your username and password."
            )
            return

        try:

            if self.first_run:

                full_name = self.full_name_entry.get().strip()

                if not full_name:
                    self.show_message(
                        "Please enter your full name."
                    )
                    return

                user = self.auth_manager.create_initial_admin(
                    full_name,
                    username,
                    password
                )

            else:

                user = self.auth_manager.login(
                    username,
                    password
                )

                if user is None:
                    self.show_message(
                        "Invalid username or password."
                    )
                    return

            self.show_message("", success=True)
            self.submit_button.configure(
                state="disabled",
                text="Please wait..."
            )

            self.after(
                100,
                lambda: self.on_login_success(user)
            )

        except ValueError as error:
            self.show_message(str(error))

        except Exception:
            self.show_message(
                "Something went wrong. Please try again."
            )

            self.submit_button.configure(
                state="normal",
                text="Create Admin Account"
                if self.first_run else "Login"
            )

    def show_message(self, message, success=False):

        color = "#22A06B" if success else "#E05252"

        self.message_label.configure(
            text=message,
            text_color=color
        )
