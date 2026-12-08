
import pytest

from database.db_manager import DatabaseManager
from services.inventory_manager import InventoryManager
from services.sales_manager import SalesManager
from services.auth_manager import AuthManager
from models.product import RegularProduct


def test_sales_operations(tmp_path):

    db_path = tmp_path / "test_sales.db"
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

        # Add test products
        laptop_id = inventory.add_product(
            RegularProduct(
                "Test Laptop",
                10000,
                10,
                "Electronics"
            ),
            current_user
        )

        keyboard_id = inventory.add_product(
            RegularProduct(
                "Test Keyboard",
                500,
                20,
                "Accessories"
            ),
            current_user
        )

        # Create sale
        sale = sales.create_sale()

        assert sale is not None
        assert len(sale.items) == 0

        # Add item
        item = sales.add_item_to_sale(sale, laptop_id, 2)

        assert item.quantity == 2
        assert len(sale.items) == 1

        # Reject invalid quantity
        with pytest.raises((ValueError, TypeError)):
            sales.add_item_to_sale(sale, keyboard_id, 0)

        # Reject insufficient stock
        with pytest.raises((ValueError, TypeError)):
            sales.add_item_to_sale(sale, laptop_id, 100)

        # Add another item
        sales.add_item_to_sale(sale, keyboard_id, 3)

        assert len(sale.items) == 2

        # Calculate total
        total = sales.calculate_total(sale)

        assert total == 21500

        # Remove item
        result = sales.remove_item_from_sale(
            sale,
            keyboard_id
        )

        assert result is True
        assert len(sale.items) == 1

        # Reject empty sale
        empty_sale = sales.create_sale()

        with pytest.raises((ValueError, TypeError)):
            sales.complete_sale(empty_sale, current_user)

        # Complete sale
        completed_sale_id = sales.complete_sale(
            sale,
            current_user
        )

        assert isinstance(completed_sale_id, int)
        assert completed_sale_id > 0

        # Check updated stock
        laptop = inventory.get_product_by_id(laptop_id)

        assert laptop["quantity"] == 8

        # Check sale saved in database
        history = sales.get_sales_history(current_user)

        assert any(
            row["sale_id"] == completed_sale_id
            for row in history
        )

    finally:
        db.close()
