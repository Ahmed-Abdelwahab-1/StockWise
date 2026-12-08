
import os

from database.db_manager import DatabaseManager
from services.auth_manager import AuthManager
from services.inventory_manager import InventoryManager
from models.product import RegularProduct


DB_NAME = "test_inventory_permissions.db"


def expect_permission_error(operation, test_name):

    try:
        operation()

    except PermissionError:
        print(f"[PASS] {test_name}")
        return

    raise AssertionError(
        f"[FAIL] {test_name}: PermissionError was not raised"
    )


def test_inventory_permissions():

    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)

    db = DatabaseManager(DB_NAME)

    try:
        auth = AuthManager(db)
        inventory = InventoryManager(db)

        # Create Admin
        admin = auth.create_initial_admin(
            "Admin Test",
            "admin_test",
            "admin12345"
        )

        # Create Employee
        employee = auth.create_employee(
            admin,
            "Employee Test",
            "employee_test",
            "employee12345"
        )

        # Admin adds a product
        product_id = inventory.add_product(
            RegularProduct("Test Laptop", 10000, 10, "Electronics"),
            admin
        )

        print("[PASS] Admin can add products")

        # Employee can view products
        products = inventory.get_all_products()

        assert len(products) > 0

        product = inventory.get_product_by_id(product_id)

        assert product is not None

        print("[PASS] Employee can view products")

        # Employee can check stock
        assert inventory.check_stock(product_id, 2) is True

        print("[PASS] Employee can check stock")

        # Employee cannot add products
        expect_permission_error(
            lambda: inventory.add_product(
                RegularProduct("Another Laptop", 8000, 5, "Electronics"),
                employee
            ),
            "Employee cannot add products"
        )

        # Employee cannot update products
        expect_permission_error(
            lambda: inventory.update_product(
                product_id,
                "Updated Laptop",
                12000,
                10,
                "Electronics",
                employee
            ),
            "Employee cannot update products"
        )

        # Employee cannot delete products
        expect_permission_error(
            lambda: inventory.delete_product(
                product_id,
                employee
            ),
            "Employee cannot delete products"
        )

        # Employee cannot adjust stock
        expect_permission_error(
            lambda: inventory.update_stock(
                product_id,
                5,
                employee
            ),
            "Employee cannot adjust stock"
        )

        # Admin can update product
        inventory.update_product(
            product_id,
            "Updated Laptop",
            12000,
            10,
            "Electronics",
            admin
        )

        print("[PASS] Admin can update products")

        # Admin can adjust stock
        inventory.update_stock(
            product_id,
            5,
            admin
        )

        updated_product = inventory.get_product_by_id(product_id)

        assert updated_product["quantity"] == 15

        print("[PASS] Admin can adjust stock")

        # Admin can delete products
        inventory.delete_product(
            product_id,
            admin
        )

        print("[PASS] Admin can delete products")

        print("\nAll inventory permission tests passed!")

    finally:
        db.close()

        if os.path.exists(DB_NAME):
            os.remove(DB_NAME)


if __name__ == "__main__":
    test_inventory_permissions()
