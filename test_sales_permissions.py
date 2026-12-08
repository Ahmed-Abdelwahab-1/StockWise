
import os

from database.db_manager import DatabaseManager
from services.auth_manager import AuthManager
from services.inventory_manager import InventoryManager
from services.sales_manager import SalesManager
from models.product import RegularProduct


DB_NAME = "test_sales_permissions.db"


def test_sales_permissions():

    # Setup
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)

    db = DatabaseManager(DB_NAME)
    auth = AuthManager(db)
    inventory = InventoryManager(db)
    sales = SalesManager(db, inventory)

    try:
        # Create users
        admin = auth.create_initial_admin(
            "Admin User", "admin", "admin12345"
        )

        employee1 = auth.create_employee(
            admin, "Employee One", "employee1", "employee123"
        )

        employee2 = auth.create_employee(
            admin, "Employee Two", "employee2", "employee123"
        )

        # Add product as admin
        product = RegularProduct(
            "Test Laptop", 10000, 20, "Electronics"
        )

        product_id = inventory.add_product(product, admin)

        # Employee 1 completes a sale
        sale1 = sales.create_sale()
        sales.add_item_to_sale(sale1, product_id, 2)

        sales.complete_sale(sale1, employee1)

        assert sale1.sale_id is not None
        print("[PASS] Employee can complete a sale")

        # Employee 2 completes another sale
        sale2 = sales.create_sale()
        sales.add_item_to_sale(sale2, product_id, 3)

        sales.complete_sale(sale2, employee2)

        print("[PASS] Second employee can complete a sale")

        # Admin completes a sale
        sale3 = sales.create_sale()
        sales.add_item_to_sale(sale3, product_id, 1)

        sales.complete_sale(sale3, admin)

        print("[PASS] Admin can complete a sale")

        # Check employee 1 history
        employee1_sales = sales.get_sales_history(employee1)

        assert len(employee1_sales) == 1
        assert employee1_sales[0]["employee_id"] == employee1.user_id

        print("[PASS] Employee sees only their own sales")

        # Check employee 2 history
        employee2_sales = sales.get_sales_history(employee2)

        assert len(employee2_sales) == 1
        assert employee2_sales[0]["employee_id"] == employee2.user_id

        print("[PASS] Second employee sees only their own sales")

        # Check admin history
        admin_sales = sales.get_sales_history(admin)

        assert len(admin_sales) == 3

        print("[PASS] Admin can see all sales")

        # Check stock deduction
        remaining_product = inventory.get_product_by_id(product_id)

        assert remaining_product["quantity"] == 14

        print("[PASS] Stock deducted correctly")

        print("\nAll sales permission tests passed!")

    finally:
        db.close()

        if os.path.exists(DB_NAME):
            os.remove(DB_NAME)


if __name__ == "__main__":
    test_sales_permissions()
