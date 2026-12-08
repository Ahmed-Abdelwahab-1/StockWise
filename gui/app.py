
import customtkinter as ctk

from gui.dashboard import DashboardFrame
from gui.login import LoginFrame
from services.permission_manager import PermissionManager
from gui.employees import EmployeesFrame
from tkinter import messagebox
from gui.products import ProductsFrame
from gui.sales import SalesFrame
from gui.suppliers import SuppliersFrame
from gui.analytics import AnalyticsFrame

class StockWiseApp(ctk.CTk):


    def __init__(self, analytics, auth_manager, inventory_manager, sales_manager, supplier_manager):
        super().__init__()

        self.analytics = analytics
        self.auth_manager = auth_manager
        self.inventory_manager = inventory_manager
        self.sales_manager = sales_manager
        self.supplier_manager = supplier_manager

        self.current_user = None
        self.current_page = "Dashboard"
        self.is_dark_mode = True

        self.title("StockWise | Inventory Management")
        self.geometry("1350x800")
        self.minsize(1100, 700)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.show_login()

    # ================= LOGIN =================

    def show_login(self):

        self.login_frame = LoginFrame(
            self,
            auth_manager=self.auth_manager,
            on_login_success=self.handle_login_success,
            first_run=not self.auth_manager.has_users()
        )

        self.login_frame.pack(
            fill="both",
            expand=True
        )

    def handle_login_success(self, user):

        self.current_user = user

        self.login_frame.destroy()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()

        self.navigate("Dashboard")

    # ================= SIDEBAR =================

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color=("#E8EDF5", "#171B26")
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_propagate(False)

        # Logo section
        logo_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        logo_frame.pack(
            fill="x",
            padx=20,
            pady=(30, 40)
        )

        ctk.CTkLabel(
            logo_frame,
            text="StockWise",
            font=("Arial", 27, "bold"),
            text_color=("#1769AA", "#4DA3FF")
        ).pack(anchor="w")

        ctk.CTkLabel(
            logo_frame,
            text="INVENTORY MANAGEMENT",
            font=("Arial", 10, "bold"),
            text_color=("gray45", "gray65")
        ).pack(anchor="w", pady=(5, 0))

        # Navigation section
        ctk.CTkLabel(
            self.sidebar,
            text="WORKSPACE",
            font=("Arial", 11, "bold"),
            text_color=("gray45", "gray60")
        ).pack(anchor="w", padx=22, pady=(0, 12))

        pages = [
            ("▦", "Dashboard", "view_dashboard"),
            ("▤", "Products", "view_products"),
            ("🛒", "Sales", "complete_sales"),
            ("♧", "Suppliers", "manage_suppliers"),
            ("▥", "Analytics", "view_analytics"),
            ("👥", "Employees", "manage_employees")
        ]
        self.nav_buttons = {}

        for icon, page, permission in pages:

            if not PermissionManager.has_permission(
                self.current_user, permission
            ):
                continue

            button = ctk.CTkButton(
                self.sidebar,
                text=f"   {icon}    {page}",
                height=48,
                corner_radius=10,
                anchor="w",
                font=("Arial", 14),
                fg_color="transparent",
                hover_color=("#D7E5F5", "#29364A"),
                text_color=("gray20", "gray85"),
                command=lambda p=page: self.navigate(p)
            )

            button.pack(
                fill="x",
                padx=12,
                pady=5
            )

            self.nav_buttons[page] = button

        # Bottom section
        bottom_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        bottom_frame.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=20
        )

        self.logout_button = ctk.CTkButton(
            bottom_frame,
            text="↪  Logout",
            height=42,
            corner_radius=8,
            fg_color="#B83232",
            hover_color="#922B2B",
            text_color="white",
            font=("Arial", 14, "bold"),
            command=self.confirm_logout
        )

        self.logout_button.pack(
            fill="x",
            pady=(0, 10)
        )

        self.theme_button = ctk.CTkButton(
            bottom_frame,
            text="☀  Switch to Light Mode",
            height=42,
            corner_radius=8,
            fg_color=("#D7E5F5", "#29364A"),
            text_color=("gray20", "white"),
            hover_color=("#C5D9EE", "#35465F"),
            command=self.toggle_theme
        )

        self.theme_button.pack(fill="x")

        ctk.CTkLabel(
            bottom_frame,
            text="StockWise v1.0",
            font=("Arial", 11),
            text_color=("gray50", "gray60")
        ).pack(pady=(15, 0))

    # ================= MAIN AREA =================

    def create_main_area(self):

        self.main_area = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color=("gray95", "#10141D")
        )

        self.main_area.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_rowconfigure(0, weight=1)

    def clear_main_area(self):

        for widget in self.main_area.winfo_children():
            widget.destroy()

    # ================= NAVIGATION =================

   
    def navigate(self, page):

        page_permissions = {
            "Dashboard": "view_dashboard",
            "Products": "view_products",
            "Sales": "complete_sales",
            "Suppliers": "manage_suppliers",
            "Analytics": "view_analytics",
            "Employees": "manage_employees"
        }

        permission = page_permissions.get(page)

        if permission is None:
            messagebox.showerror(
                "Navigation Error",
                "Page not found."
            )
            return

        if not PermissionManager.has_permission(
            self.current_user, permission
        ):
            messagebox.showerror(
                "Access Denied",
                "You don't have permission to access this page."
            )
            return

        self.current_page = page

        for name, button in self.nav_buttons.items():

            if name == page:
                button.configure(
                    fg_color=("#C5DDF5", "#1D4F85"),
                    text_color=("#124B7A", "white")
                )
            else:
                button.configure(
                    fg_color="transparent",
                    text_color=("gray20", "gray85")
                )

        self.clear_main_area()

        if page == "Dashboard":
            self.show_dashboard()

        elif page == "Employees":
            self.show_employees()

        elif page == "Products":
            self.show_products()

        elif page == "Sales":
            self.show_sales()

        elif page == "Suppliers":
            self.show_suppliers()

        elif page == "Analytics":
            self.show_analytics()

        else:
            self.show_placeholder(page)

    # ================= PAGES =================

    def show_dashboard(self):

        dashboard = DashboardFrame(
            self.main_area,
            analytics=self.analytics
        )

        dashboard.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=30,
            pady=25
        )

    def show_placeholder(self, page):

        label = ctk.CTkLabel(
            self.main_area,
            text=f"{page}\n\nComing Soon",
            font=("Arial", 30, "bold")
        )

        label.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

    def show_employees(self):

        self.clear_main_area()

        self.employees_frame = EmployeesFrame(
            self.main_area,
            auth_manager=self.auth_manager,
            current_user=self.current_user
        )

        self.employees_frame.pack(
            fill="both",
            expand=True
        )


    def show_products(self):

        products_frame = ProductsFrame(
            self.main_area,
            self.inventory_manager,
            self.supplier_manager,
            self.current_user
        )

        products_frame.pack(fill="both", expand=True)


    def show_sales(self):
        self.clear_main_area()

        sales_frame = SalesFrame(
            self.main_area,
            self.sales_manager,
            self.inventory_manager,
            self.current_user
        )

        sales_frame.pack(fill="both", expand=True)

    def show_suppliers(self):

        self.clear_main_area()

        suppliers_frame = SuppliersFrame(
            self.main_area,
            self.supplier_manager,
            self.current_user
        )

        suppliers_frame.pack(
            fill="both",
            expand=True
        )

    def show_analytics(self):
        analytics_frame = AnalyticsFrame(
            self.main_area,
            analytics=self.analytics
        )
        analytics_frame.pack(fill="both", expand=True)

    def logout(self):

        self.current_user = None

        # Remove all existing application widgets
        for widget in self.winfo_children():
            widget.destroy()

        # Show login screen again
        self.show_login()

    def confirm_logout(self):

        confirm = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if confirm:
            self.logout()

    # ================= THEME =================

    def toggle_theme(self):

        if self.is_dark_mode:
            ctk.set_appearance_mode("light")
            self.is_dark_mode = False
            self.theme_button.configure(
                text="☾  Switch to Dark Mode"
            )

        else:
            ctk.set_appearance_mode("dark")
            self.is_dark_mode = True
            self.theme_button.configure(
                text="☀  Switch to Light Mode"
            )
