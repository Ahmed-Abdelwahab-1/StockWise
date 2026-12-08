
import pytest

from models.supplier import Supplier


# 1. Valid supplier
def test_valid_supplier():
    supplier = Supplier(
        "Ahmed Company",
        "+201001234567",
        "ahmed@gmail.com",
        "Cairo, Egypt"
    )

    assert supplier.name == "Ahmed Company"
    assert supplier.email == "ahmed@gmail.com"


# 2. Empty name
def test_empty_name():
    with pytest.raises((ValueError, TypeError)):
        Supplier(
            "",
            "+201001234567",
            "ahmed@gmail.com",
            "Cairo"
        )


# 3. Invalid email
def test_invalid_email():
    with pytest.raises((ValueError, TypeError)):
        Supplier(
            "Ahmed Company",
            "+201001234567",
            "invalid-email",
            "Cairo"
        )


# 4. Invalid phone
def test_invalid_phone():
    with pytest.raises((ValueError, TypeError)):
        Supplier(
            "Ahmed Company",
            "abc123",
            "ahmed@gmail.com",
            "Cairo"
        )


# 5. Email setter validation
def test_email_setter():
    supplier = Supplier(
        "Ahmed Company",
        "+201001234567",
        "ahmed@gmail.com",
        "Cairo"
    )

    with pytest.raises((ValueError, TypeError)):
        supplier.email = "wrong-email"


# 6. Phone setter validation
def test_phone_setter():
    supplier = Supplier(
        "Ahmed Company",
        "+201001234567",
        "ahmed@gmail.com",
        "Cairo"
    )

    with pytest.raises((ValueError, TypeError)):
        supplier.phone = "invalid"
