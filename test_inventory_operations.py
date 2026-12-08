
import pytest

from database.db_manager import DatabaseManager
from services.inventory_manager import InventoryManager
from services.auth_manager import AuthManager
from models.product import RegularProduct


def test_inventory_operations(tmp_path):

    # Create temporary database
    db_path = tmp_path / "test_stockwise.db"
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

        # 1. Add product
        product = RegularProduct(
            "Test Mouse",
            500,
            20,
            "Accessories"
        )

        product_id = inventory.add_product(
            product,
            current_user
        )

        assert isinstance(product_id, int)
        assert product_id > 0

        # 2. Get all products
        products = inventory.get_all_products()

        assert any(
            p["product_id"] == product_id
            for p in products
        )

        # 3. Get product by ID
        found = inventory.get_product_by_id(product_id)

        assert found["name"] == "Test Mouse"
        assert found["quantity"] == 20

        # 4. Update product
        inventory.update_product(
            product_id,
            "Gaming Mouse",
            750,
            20,
            "Accessories",
            current_user
        )

        updated = inventory.get_product_by_id(product_id)

        assert updated["name"] == "Gaming Mouse"
        assert updated["price"] == 750

        # 5. Increase stock
        inventory.update_stock(
            product_id,
            10,
            current_user
        )

        assert inventory.get_product_by_id(
            product_id
        )["quantity"] == 30

        # 6. Decrease stock
        inventory.update_stock(
            product_id,
            -5,
            current_user
        )

        assert inventory.get_product_by_id(
            product_id
        )["quantity"] == 25

        # 7. Reject negative stock
        with pytest.raises((ValueError, TypeError)):
            inventory.update_stock(
                product_id,
                -100,
                current_user
            )

        # 8. Reject invalid product ID
        with pytest.raises(ValueError):
            inventory.get_product_by_id(-1)

        # 9. Reject nonexistent product
        with pytest.raises(ValueError):
            inventory.get_product_by_id(999999)

        # 10. Check stock
        assert inventory.check_stock(product_id, 10) is True
        assert inventory.check_stock(product_id, 100) is False

        # 11. Delete product
        inventory.delete_product(
            product_id,
            current_user
        )

        with pytest.raises(ValueError):
            inventory.get_product_by_id(product_id)

    finally:
        db.close()
