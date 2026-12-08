
from database.db_manager import DatabaseManager
from services.inventory_manager import InventoryManager
from services.sales_manager import SalesManager
from services.auth_manager import AuthManager
from models.product import RegularProduct
from models.sales import Sale, SaleItem


def test_rollback(tmp_path):

    db_path = tmp_path / "test_rollback.db"
    db = DatabaseManager(str(db_path))

    try:
        # Create Admin
        auth_manager = AuthManager(db)

        auth_manager.create_initial_admin(
            "Test Admin",
            "testadmin",
            "Admin123"
        )

        current_user = auth_manager.login(
            "testadmin",
            "Admin123"
        )

        inventory = InventoryManager(db)
        sales = SalesManager(db, inventory)

        # Create test products
        laptop_id = inventory.add_product(
            RegularProduct(
                "Rollback Laptop",
                10000,
                10,
                "Electronics"
            ),
            current_user
        )

        keyboard_id = inventory.add_product(
            RegularProduct(
                "Rollback Keyboard",
                500,
                20,
                "Accessories"
            ),
            current_user
        )

        # Create sale directly to bypass initial stock validation
        sale = Sale()

        sale.add_item(
            SaleItem(
                laptop_id,
                "Rollback Laptop",
                2,
                10000
            )
        )

        sale.add_item(
            SaleItem(
                keyboard_id,
                "Rollback Keyboard",
                100,
                500
            )
        )

        # Save database state before transaction
        laptop_before = inventory.get_product_by_id(laptop_id)
        keyboard_before = inventory.get_product_by_id(keyboard_id)

        sales_before = len(
            sales.get_sales_history(current_user)
        )

        # Attempt transaction
        try:
            db.save_sale_transaction(
                sale,
                current_user.user_id
            )

            assert False, "Expected transaction to fail"

        except ValueError:
            pass

        # Check stock after failed transaction
        laptop_after = inventory.get_product_by_id(laptop_id)
        keyboard_after = inventory.get_product_by_id(keyboard_id)

        assert laptop_after["quantity"] == laptop_before["quantity"]
        assert keyboard_after["quantity"] == keyboard_before["quantity"]

        # Check that no sale was saved
        sales_after = len(
            sales.get_sales_history(current_user)
        )

        assert sales_after == sales_before

    finally:
        db.close()
