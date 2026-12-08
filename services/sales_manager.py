
from database.db_manager import DatabaseManager
from services.inventory_manager import InventoryManager
from models.sales import Sale, SaleItem
from services.permission_manager import PermissionManager


class SalesManager:
    def __init__(self, db: DatabaseManager, inventory_manager: InventoryManager):
        self.__db = db
        self.__inventory = inventory_manager

    def create_sale(self):
        """Create a new empty sale."""
        return Sale()

    def add_item_to_sale(self, sale, product_id, quantity):
        """Add a product to the sale after checking stock."""

        if not isinstance(sale, Sale):
            raise TypeError("Expected a Sale object")

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        product = self.__inventory.get_product_by_id(product_id)

        if not self.__inventory.check_stock(product_id, quantity):
            raise ValueError(
                f"Insufficient stock for {product['name']}"
            )

        item = SaleItem(
            product_id=product["product_id"],
            product_name=product["name"],
            quantity=quantity,
            unit_price=product["price"]
        )

        sale.add_item(item)

        return item

    def remove_item_from_sale(self, sale, product_id):
        """Remove a product from the sale."""

        if not isinstance(sale, Sale):
            raise TypeError("Expected a Sale object")

        return sale.remove_item(product_id)

    def calculate_total(self, sale):
        """Calculate the total amount of the sale."""

        if not isinstance(sale, Sale):
            raise TypeError("Expected a Sale object")

        return sale.total_amount

    def complete_sale(self, sale, current_user):
        """Save sale and update stock using a database transaction."""

        if not isinstance(sale, Sale):
            raise TypeError("Expected a Sale object")

        PermissionManager.check_permission(current_user, "complete_sales")

        if not sale.items:
            raise ValueError("Cannot complete an empty sale")

        sale_id = self.__db.save_sale_transaction(
            sale,
            employee_id=current_user.user_id
        )

        sale.set_sale_id(sale_id)

        return sale_id
    
    def get_sales_history(self, current_user):
        """Return sales history based on user permissions."""

        if PermissionManager.has_permission(current_user, "view_all_sales"):

            return self.__db.fetch_all(
                "SELECT * FROM Sales ORDER BY sale_id DESC"
            )

        PermissionManager.check_permission(current_user, "view_own_sales")

        return self.__db.fetch_all(
            """
            SELECT *
            FROM Sales
            WHERE employee_id = ?
            ORDER BY sale_id DESC
            """,
            (current_user.user_id,)
        )