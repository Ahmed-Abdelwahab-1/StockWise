
from database.db_manager import DatabaseManager
from services.analytics import Analytics


db = DatabaseManager()
analytics = Analytics(db)

print("Analytics Dashboard")

print("Total Revenue:", analytics.get_total_revenue())

print("Total Sales:", analytics.get_total_sales())

print("Total Products:", analytics.get_total_products())

print("Inventory Value:", analytics.get_inventory_value())

print("\nLow Stock Products:")

low_stock = analytics.get_low_stock_products()

for product in low_stock:
    print(
        f"{product['name']} | "
        f"Quantity: {product['quantity']}"
    )


print("\nBest Selling Products:")

best_products = analytics.get_best_selling_products()

for product in best_products:
    print(
        f"{product['name']} | "
        f"Sold: {product['total_quantity_sold']} | "
        f"Revenue: {product['total_revenue']}"
    )


print("\nSales Statistics:")

statistics = analytics.get_sales_statistics()

for stat in statistics:
    print(
        f"Date: {stat['sale_day']} | "
        f"Sales: {stat['total_sales']} | "
        f"Revenue: {stat['total_revenue']}"
    )


print("\nSales By Category:")

categories = analytics.get_sales_by_category()

for category in categories:
    print(
        f"{category['category']} | "
        f"Quantity: {category['total_quantity_sold']} | "
        f"Revenue: {category['total_revenue']}"
    )

db.close()
