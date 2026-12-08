
from database.db_manager import DatabaseManager
from models.product import RegularProduct, PerishableProduct


db = DatabaseManager()

# Add supplier
supplier_id = db.add_supplier(
    "Tech Supplier",
    "01012345678",
    "supplier@gmail.com",
    "Cairo"
)

print("Supplier ID:", supplier_id)

# Create product objects
laptop = RegularProduct(
    "Laptop",
    25000,
    10,
    "Electronics"
)

milk = PerishableProduct(
    "Milk",
    30,
    50,
    "Food",
    "2026-12-15"
)

# Add products
laptop_id = db.add_product(laptop, supplier_id)
milk_id = db.add_product(milk)

print("Laptop ID:", laptop_id)
print("Milk ID:", milk_id)

# Get all products
products = db.get_products()

for product in products:
    print(dict(product))

# Get one product
result = db.get_product(laptop_id)

print("Selected Product:", dict(result))

db.close()