
import customtkinter as ctk


class DashboardFrame(ctk.CTkFrame):

    def __init__(self, parent, analytics):
        super().__init__(parent, fg_color="transparent")

        self.analytics = analytics

        self.create_header()
        self.create_refresh_button()
        self.create_statistics()
        

    def create_header(self):

        header_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header_frame.pack(
            fill="x",
            pady=(10, 25)
        )

        ctk.CTkLabel(
            header_frame,
            text="Dashboard",
            font=("Arial", 30, "bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            header_frame,
            text="Overview of your business performance",
            font=("Arial", 13),
            text_color="gray"
        ).pack(anchor="w", pady=(5, 0))


    def create_refresh_button(self):

        refresh_button = ctk.CTkButton(
            self,
            text="↻ Refresh Dashboard",
            width=160,  
            height=35,
            corner_radius=8,
            command=self.refresh_dashboard
        )

        refresh_button.pack(
            anchor="e",
            padx=10,
            pady=(0, 10)
        )


    def create_statistics(self):

        stats_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        stats_frame.pack(fill="x")

        stats_frame.grid_columnconfigure(
            (0, 1),
            weight=1,
            uniform="card"  
        )

        statistics = [
            (
                "Total Revenue",
                f"${self.analytics.get_total_revenue():,.2f}"
            ),
            (
                "Total Sales",
                str(self.analytics.get_total_sales())
            ),
            (
                "Total Products",
                str(self.analytics.get_total_products())
            ),
            (
                "Inventory Value",
                f"${self.analytics.get_inventory_value():,.2f}"
            )
        ]

        for index, (title, value) in enumerate(statistics):

            row = index // 2
            column = index % 2

            self.create_stat_card(
                stats_frame,
                title,
                value,
                row,
                column
            )

    def refresh_dashboard(self):

        for widget in self.winfo_children():
            widget.destroy()

        self.create_header()
        self.create_refresh_button()
        self.create_statistics()

    def create_stat_card(
        self,
        parent,
        title,
        value,
        row,
        column
    ):

        card = ctk.CTkFrame(
            parent,
            corner_radius=15,
            height=140,
            border_width=1,
            border_color=("gray80", "gray25"),
            fg_color=("gray98", "#252525")
        )

        card.grid(
            row=row,
            column=column,
            padx=10,
            pady=10,
            sticky="nsew"
        )
        card.grid_propagate(False)

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 14, "bold"),
            text_color=("gray40", "gray70")
        )
        title_label.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 28, "bold"),
            text_color=("#2563EB", "#60A5FA")
        )
        value_label.pack(
            anchor="w",
            padx=20
        )
    