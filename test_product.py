
from models.product import RegularProduct, PerishableProduct

product1 = RegularProduct(
    "Laptop",
    25000,
    5,
    "Electronics"
)

product2 = PerishableProduct(
    "Milk",
    30,
    20,
    "Food",
    "2026-12-15"
)

print(product1)
print(product2)

print("Total Stock Value:", product1.get_total_value())

# Test Encapsulation and Validation
try:
    product1.price = -100
except ValueError as error:
    print("Validation:", error)

# Test Polymorphism
products = [product1, product2]

for product in products:
    print(product.get_product_type())
