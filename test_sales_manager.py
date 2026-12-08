
from database.db_manager import DatabaseManager
from services.inventory_manager import InventoryManager
from services.sales_manager import SalesManager
from services.auth_manager import AuthManager
from models.product import RegularProduct


def test_sales_manager(tmp_path):

    db_path = tmp_path / "test_sales_manager.db"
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
        sales_manager = SalesManager(db, inventory)

        # Add test products with sufficient stock
        laptop = RegularProduct(
            "Laptop",
            25000,
            150,
            "Electronics"
        )

        keyboard = RegularProduct(
            "Keyboard",
            800,
            20,
            "Electronics"
        )

        laptop_id = inventory.add_product(
            laptop,
            current_user
        )

        keyboard_id = inventory.add_product(
            keyboard,
            current_user
        )

        # Create a sale
        sale = sales_manager.create_sale()

        # Add products to sale
        sales_manager.add_item_to_sale(sale, laptop_id, 2)
        sales_manager.add_item_to_sale(sale, keyboard_id, 3)

        # Add more of the same product
        sales_manager.add_item_to_sale(sale, laptop_id, 100)

        # Verify cart quantities
        assert len(sale.items) == 2

        laptop_item = next(
            item for item in sale.items
            if item.product_id == laptop_id
        )

        assert laptop_item.quantity == 102

        # Verify total
        expected_total = (102 * 25000) + (3 * 800)

        assert sales_manager.calculate_total(sale) == expected_total

        # Complete sale
        sale_id = sales_manager.complete_sale(
            sale,
            current_user
        )

        assert sale_id is not None

        # Check updated stock
        updated_laptop = inventory.get_product_by_id(laptop_id)
        updated_keyboard = inventory.get_product_by_id(keyboard_id)

        assert updated_laptop["quantity"] == 48
        assert updated_keyboard["quantity"] == 17

        # Check sales history
        history = sales_manager.get_sales_history(current_user)

        assert len(history) == 1
        assert history[0]["total_amount"] == expected_total

    finally:
        db.close()
