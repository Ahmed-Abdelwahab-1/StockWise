
from database.db_manager import DatabaseManager
from services.inventory_manager import InventoryManager
from services.auth_manager import AuthManager
from models.product import RegularProduct


def test_inventory_operations(tmp_path):

    # Create a separate test database
    db_path = tmp_path / "test_inventory.db"
    db = DatabaseManager(str(db_path))

    try:
        # Create Admin user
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

        # Add product
        product = RegularProduct(
            "Keyboard",
            800,
            15,
            "Electronics"
        )

        product_id = inventory.add_product(
            product,
            current_user
        )

        assert product_id is not None

        # Get all products
        products = inventory.get_all_products()

        assert len(products) == 1

        # Search product
        found = inventory.get_product_by_id(product_id)

        assert found["name"] == "Keyboard"
        assert found["quantity"] == 15

        # Check stock
        assert inventory.check_stock(product_id, 5) is True
        assert inventory.check_stock(product_id, 20) is False

        # Update stock
        inventory.update_stock(
            product_id,
            -3,
            current_user
        )

        updated = inventory.get_product_by_id(product_id)

        assert updated["quantity"] == 12

    finally:
        db.close()
