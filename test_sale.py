
from models.sales import Sale, SaleItem

# Create sale items
item1 = SaleItem(
    product_id=1,
    product_name="Laptop",
    quantity=2,
    unit_price=25000
)

item2 = SaleItem(
    product_id=3,
    product_name="Keyboard",
    quantity=3,
    unit_price=800
)

# Create sale
sale = Sale()

sale.add_item(item1)
sale.add_item(item2)

# Display sale items
print("Sale Items:")

for item in sale.items:
    print(item)

# Display total
print("\nSale Information:")
print(sale)

print("\nTotal Amount:", sale.total_amount)

# Test remove item
sale.remove_item(3)

print("\nAfter Removing Keyboard:")
print(sale)

# Test validation
try:
    SaleItem(1, "Laptop", -2, 25000)
except ValueError as e:
    print("\nValidation Error:", e)