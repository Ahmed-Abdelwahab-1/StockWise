
from database.db_manager import DatabaseManager
from services.inventory_manager import InventoryManager
from services.sales_manager import SalesManager
from services.analytics import Analytics
from services.auth_manager import AuthManager
from models.product import RegularProduct


def test_analytics(tmp_path):

    # Create separate test database
    db_path = tmp_path / "test_analytics.db"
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
        analytics = Analytics(db)

        # Add products
        laptop_id = inventory.add_product(
            RegularProduct(
                "Analytics Laptop",
                10000,
                10,
                "Electronics"
            ),
            current_user
        )

        mouse_id = inventory.add_product(
            RegularProduct(
                "Analytics Mouse",
                500,
                3,
                "Accessories"
            ),
            current_user
        )

        # First sale
        sale1 = sales.create_sale()
        sales.add_item_to_sale(sale1, laptop_id, 2)
        sales.add_item_to_sale(sale1, mouse_id, 1)
        sales.complete_sale(sale1, current_user)

        # Second sale
        sale2 = sales.create_sale()
        sales.add_item_to_sale(sale2, laptop_id, 1)
        sales.complete_sale(sale2, current_user)

        # Total revenue
        assert analytics.get_total_revenue() == 30500

        # Total sales
        assert analytics.get_total_sales() == 2

        # Total products
        assert analytics.get_total_products() == 2

        # Inventory value
        expected_value = (7 * 10000) + (2 * 500)
        assert analytics.get_inventory_value() == expected_value

        # Best selling products
        best_products = analytics.get_best_selling_products()

        assert best_products[0]["name"] == "Analytics Laptop"
        assert best_products[0]["total_quantity_sold"] == 3

        # Sales statistics
        statistics = analytics.get_sales_statistics()

        assert len(statistics) == 1
        assert statistics[0]["total_sales"] == 2
        assert statistics[0]["total_revenue"] == 30500

        # Sales by category
        categories = analytics.get_sales_by_category()

        assert len(categories) == 2
        assert sum(
            c["total_revenue"] for c in categories
        ) == 30500

        # Low stock products
        low_stock = analytics.get_low_stock_products(5)

        assert any(
            p["product_id"] == mouse_id
            for p in low_stock
        )

    finally:
        db.close()
