
import customtkinter as ctk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class AnalyticsFrame(ctk.CTkFrame):

    def __init__(self, parent, analytics):
        super().__init__(parent, fg_color="transparent")

        self.analytics = analytics

        # Scrollable container
        self.scrollable_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )

        self.scrollable_frame.pack(
            fill="both",
            expand=True
        )

        self.create_header()
        self.create_refresh_button()
        self.create_statistics()
        self.create_best_selling_products()
        self.create_low_stock_products()
        self.create_sales_by_category_chart()
        self.create_sales_statistics_chart()
        self.create_revenue_trend_chart()

    def create_header(self):

        header = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=25,
            pady=(25, 15)
        )

        ctk.CTkLabel(
            header,
            text="Analytics Dashboard",
            font=("Arial", 28, "bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Monitor your business performance",
            font=("Arial", 13),
            text_color="gray"
        ).pack(anchor="w", pady=(5, 0))

    def create_statistics(self):

        stats_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        stats_frame.pack(
            fill="x",
            padx=25,
            pady=15
        )

        stats = [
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

        for index, (title, value) in enumerate(stats):

           card = ctk.CTkFrame(
                stats_frame,
                corner_radius=15,
                height=140,
                border_width=1,
                border_color=("gray80", "gray25")
            )
           
           card.grid_propagate(False)

           card.configure(
                fg_color=("gray98", "#252525")
            )

           card.grid(
                row=0,
                column=index,
                padx=8,
                pady=5,
                sticky="nsew"
            )

           stats_frame.grid_columnconfigure(
                index,
                weight=1
            )

           ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 13, "bold"),
                text_color=("gray40", "gray70")
            ).pack(pady=(25, 12))

           ctk.CTkLabel(
                card,
                text=value,
                font=("Arial", 24, "bold"),
                text_color=("#2563EB", "#60A5FA")
            ).pack()

    def create_best_selling_products(self):

        # Main container
        section = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=12
        )

        section.pack(
            fill="both",
            expand=True,
            padx=33,
            pady=20
        )

        # Section title
        ctk.CTkLabel(
            section,
            text="Best-Selling Products",
            font=("Arial", 20, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 15)
        )

        # Table header
        table_header = ctk.CTkFrame(
            section,
            fg_color="transparent"
        )

        table_header.pack(fill="x", padx=20)

        columns = [
            ("Product Name", 0.4),
            ("Quantity Sold", 0.3),
            ("Revenue", 0.3)
        ]

        for title, weight in columns:

            ctk.CTkLabel(
                table_header,
                text=title,
                font=("Arial", 13, "bold"),
                text_color="gray"
            ).pack(
                side="left",
                fill="x",
                expand=True
            )

        # Products rows
        products = self.analytics.get_best_selling_products(limit=5)

        if not products:

            ctk.CTkLabel(
                section,
                text="No sales data available yet.",
                font=("Arial", 14),
                text_color="gray"
            ).pack(
                pady=25
            )

            return

        for product in products:

            row = ctk.CTkFrame(
                section,
                fg_color="transparent"
            )

            row.pack(fill="x", padx=20, pady=8)

            ctk.CTkLabel(
                row,
                text=product["name"],
                font=("Arial", 13)
            ).pack(side="left", fill="x", expand=True)

            ctk.CTkLabel(
                row,
                text=str(product["total_quantity_sold"]),
                font=("Arial", 13)
            ).pack(side="left", fill="x", expand=True)

            ctk.CTkLabel(
                row,
                text=f"${product['total_revenue']:,.2f}",
                font=("Arial", 13)
            ).pack(side="left", fill="x", expand=True)

    def create_low_stock_products(self):

        section = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=12
        )

        section.pack(
            fill="both",
            expand=True,
            padx=33,
            pady=10
        )

        ctk.CTkLabel(
            section,
            text="Low Stock Products",
            font=("Arial", 20, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 15)
        )

        table_header = ctk.CTkFrame(
            section,
            fg_color="transparent"
        )

        table_header.pack(fill="x", padx=20)

        headers = ["Product Name", "Category", "Available Quantity"]

        for title in headers:
            ctk.CTkLabel(
                table_header,
                text=title,
                font=("Arial", 13, "bold"),
                text_color="gray"
            ).pack(
                side="left",
                fill="x",
                expand=True
            )

        products = self.analytics.get_low_stock_products(threshold=5)

        if not products:
            ctk.CTkLabel(
                section,
                text="All products have sufficient stock.",
                font=("Arial", 14),
                text_color="#16A34A"
            ).pack(pady=25)

            return

        for product in products:

            row = ctk.CTkFrame(
                section,
                fg_color="transparent"
            )

            row.pack(fill="x", padx=20, pady=8)

            ctk.CTkLabel(
                row,
                text=product["name"],
                font=("Arial", 13)
            ).pack(side="left", fill="x", expand=True)

            ctk.CTkLabel(
                row,
                text=product["category"],
                font=("Arial", 13)
            ).pack(side="left", fill="x", expand=True)

            ctk.CTkLabel(
                row,
                text=str(product["quantity"]),
                font=("Arial", 13),
                text_color="#E67E22"
            ).pack(side="left", fill="x", expand=True)

    
    def style_chart(self, figure, axis):

        is_dark = ctk.get_appearance_mode() == "Dark"

        if is_dark:
            background = "#242424"
            text_color = "#FFFFFF"
            grid_color = "#555555"
        else:
            background = "#FFFFFF"
            text_color = "#222222"
            grid_color = "#DDDDDD"

        # Figure background
        figure.set_facecolor(background)
        axis.set_facecolor(background)

        # Titles and labels
        axis.title.set_color(text_color)
        axis.xaxis.label.set_color(text_color)
        axis.yaxis.label.set_color(text_color)

        # Tick labels
        axis.tick_params(
            axis="both",
            colors=text_color
        )

        # Grid
        axis.grid(
            True,
            linestyle="--",
            alpha=0.3,
            color=grid_color
        )

        # Remove top and right borders
        axis.spines["top"].set_visible(False)
        axis.spines["right"].set_visible(False)

        axis.spines["bottom"].set_color(grid_color)
        axis.spines["left"].set_color(grid_color)


    def create_sales_by_category_chart(self):

        chart_frame = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=12
        )

        chart_frame.pack(
            fill="both",
            expand=True,
            padx=33,
            pady=15
        )

        ctk.CTkLabel(
            chart_frame,
            text="Sales by Category",
            font=("Arial", 20, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=15
        )

        categories = self.analytics.get_sales_by_category()

       # print("Category Data:", [dict(item) for item in categories])

        if not categories:

            ctk.CTkLabel(
                chart_frame,
                text="No category sales data available yet.",
                font=("Arial", 14),
                text_color="gray"
            ).pack(pady=35)

            return

        category_names = [
            item["category"] for item in categories
        ]

        revenues = [
            item["total_revenue"] for item in categories
        ]

        figure = Figure(
            figsize=(8, 4),
            dpi=100
        )

        axis = figure.add_subplot(111)
        self.style_chart(figure, axis)

        axis.bar(
            category_names,
            revenues,
            color="#3B82F6",
            width=0.6
        )

        axis.set_title("Revenue by Category")
        axis.set_xlabel("Category")
        axis.set_ylabel("Revenue")

        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure,
            master=chart_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    
    def create_sales_statistics_chart(self):

        chart_frame = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=12
        )

        chart_frame.pack(
            fill="both",
            expand=True,
            padx=33,
            pady=15
        )

        ctk.CTkLabel(
            chart_frame,
            text="Daily Sales Trend",
            font=("Arial", 20, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=15
        )

        sales_data = self.analytics.get_sales_statistics()

        if not sales_data:

            ctk.CTkLabel(
                chart_frame,
                text="No daily sales data available yet.",
                font=("Arial", 14),
                text_color="gray"
            ).pack(pady=35)

            return
        
        dates = [
            item["sale_day"] for item in sales_data
        ]

        total_sales = [
            item["total_sales"] for item in sales_data
        ]

        figure = Figure(
            figsize=(8, 4),
            dpi=100
        )

        axis = figure.add_subplot(111)
        self.style_chart(figure, axis)

        axis.plot(
            dates,
            total_sales,
            marker="o",
            linewidth=2.5,
            color="#3B82F6",
            markersize=7
        )
        axis.set_title("Number of Sales per Day")
        axis.set_xlabel("Date")
        axis.set_ylabel("Total Sales")

        axis.tick_params(
            axis="x",
            rotation=30
        )

        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure,
            master=chart_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    
    def create_refresh_button(self):

        button_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )

        button_frame.pack(
            fill="x",
            padx=33,
            pady=5
        )

        refresh_button = ctk.CTkButton(
            button_frame,
            text="↻ Refresh Analytics",
            width=160,
            height=35,
            corner_radius=8,
            command=self.refresh_analytics
        )

        refresh_button.pack(side="right")

    
    def create_revenue_trend_chart(self):

        chart_frame = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=12
        )

        chart_frame.pack(
            fill="both",
            expand=True,
            padx=33,
            pady=15
        )

        ctk.CTkLabel(
            chart_frame,
            text="Revenue Trend",
            font=("Arial", 20, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=15
        )

        sales_data = self.analytics.get_sales_statistics()

        if not sales_data:

            ctk.CTkLabel(
                chart_frame,
                text="No revenue data available yet.",
                font=("Arial", 14),
                text_color="gray"
            ).pack(pady=35)

            return

        dates = [
            item["sale_day"] for item in sales_data
        ]

        revenues = [
            item["total_revenue"] for item in sales_data
        ]

        figure = Figure(
            figsize=(8, 4),
            dpi=100
        )

        axis = figure.add_subplot(111)
        self.style_chart(figure, axis)

        axis.plot(
            dates,
            revenues,
            marker="o",
            linewidth=2.5,
            color="#10B981",
            markersize=7
        )
        axis.set_title("Daily Revenue")
        axis.set_xlabel("Date")
        axis.set_ylabel("Revenue")

        axis.tick_params(
            axis="x",
            rotation=30
        )

        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure,
            master=chart_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )


    
    def refresh_analytics(self):

        # Remove all existing sections
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        # Recreate all sections with fresh database data
        self.create_header()
        self.create_refresh_button()
        self.create_statistics()
        self.create_best_selling_products()
        self.create_low_stock_products()
        self.create_sales_by_category_chart()
        self.create_sales_statistics_chart()
        self.create_revenue_trend_chart()
