
from models.supplier import Supplier

supplier = Supplier(
    "Ahmed Company",
    "+201001234567",
    "ahmed@gmail.com",
    "Cairo, Egypt"
)

print(supplier)

# Test properties
print("Name:", supplier.name)
print("Email:", supplier.email)

# Test validation
try:
    supplier.email = "invalid-email"
except ValueError as e:
    print("Validation Error:", e)
