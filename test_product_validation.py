
import pytest

from models.product import Product, RegularProduct, PerishableProduct


# 1. Valid product creation
def test_valid_regular_product():
    product = RegularProduct(
        "Laptop", 25000, 10, "Electronics"
    )

    assert product.name == "Laptop"
    assert product.price == 25000
    assert product.quantity == 10


# 2. Negative price
def test_negative_price():
    with pytest.raises((ValueError, TypeError)):
        RegularProduct("Laptop", -100, 10, "Electronics")


# 3. Negative quantity
def test_negative_quantity():
    with pytest.raises((ValueError, TypeError)):
        RegularProduct("Laptop", 1000, -5, "Electronics")


# 4. Empty name
def test_empty_name():
    with pytest.raises((ValueError, TypeError)):
        RegularProduct("", 1000, 5, "Electronics")


# 5. Empty category
def test_empty_category():
    with pytest.raises((ValueError, TypeError)):
        RegularProduct("Laptop", 1000, 5, "")


# 6. Invalid price type
def test_invalid_price_type():
    with pytest.raises((ValueError, TypeError)):
        RegularProduct("Laptop", "expensive", 5, "Electronics")


# 7. Invalid quantity type
def test_invalid_quantity_type():
    with pytest.raises((ValueError, TypeError)):
        RegularProduct("Laptop", 1000, 2.5, "Electronics")


# 8. Invalid expiry date
def test_invalid_expiry_date():
    with pytest.raises((ValueError, TypeError)):
        PerishableProduct(
            "Milk", 50, 20, "Food", "2026-15-40"
        )


# 9. Valid perishable product
def test_valid_perishable_product():
    product = PerishableProduct(
        "Milk", 50, 20, "Food", "2027-01-01"
    )

    assert product.expiry_date == "2027-01-01"


# 10. Setter validation
def test_price_setter():
    product = RegularProduct(
        "Laptop", 1000, 5, "Electronics"
    )

    with pytest.raises((ValueError, TypeError)):
        product.price = -500


# 11. Abstract class
def test_abstract_product():
    with pytest.raises((ValueError, TypeError)):
        Product("Laptop", 1000, 5, "Electronics")
