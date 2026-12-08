
from database.db_manager import DatabaseManager
from services.permission_manager import PermissionManager

class InventoryManager:
    def __init__(self, db: DatabaseManager):
        self.__db = db

    def _check_permission(self, current_user, permission):

        PermissionManager.check_permission(
            current_user,
            permission
        )

    def add_product(self, product, current_user, supplier_id=None):
        """Add a new product to the inventory."""

        self._check_permission(
            current_user,
            "add_products"
        )

        return self.__db.add_product(
            product,
            supplier_id
        )
    
    def get_all_products(self):
        """Return all products from the database."""
        return self.__db.get_products()

    def get_product_by_id(self, product_id):
        """Find a product using its ID."""
        if not isinstance(product_id, int) or isinstance(product_id, bool) or product_id <= 0:
            raise ValueError("Invalid product ID")

        product = self.__db.get_product(product_id)

        if product is None:
            raise ValueError("Product not found")

        return product

    
    def update_product(
        self,
        product_id,
        name,
        price,
        quantity,
        category,
        current_user,
        supplier_id=None
    ):
        """Update an existing product."""

        self._check_permission(
            current_user,
            "edit_products"
        )

        self.get_product_by_id(product_id)

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty")

        if not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0:
            raise ValueError("Price must be a non-negative number")

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer")

        if not isinstance(category, str) or not category.strip():
            raise ValueError("Category cannot be empty")

        return self.__db.update_product(
            product_id,
            name.strip(),
            price,
            quantity,
            category.strip(),
            supplier_id
        )


    def delete_product(self, product_id, current_user):
        """Delete a product from the inventory."""

        self._check_permission(
            current_user,
            "delete_products"
        )

        self.get_product_by_id(product_id)

        return self.__db.delete_product(product_id)

    def update_stock(self, product_id, quantity_change, current_user):
        """Increase or decrease product stock."""

        self._check_permission(
            current_user,
            "adjust_stock"
        )

        if not isinstance(quantity_change, int) or isinstance(quantity_change, bool):
            raise ValueError("Quantity change must be an integer")

        product = self.get_product_by_id(product_id)
        new_quantity = product["quantity"] + quantity_change

        if new_quantity < 0:
            raise ValueError("Insufficient stock")

        return self.__db.update_product(
            product_id,
            product["name"],
            product["price"],
            new_quantity,
            product["category"]
        )

    def check_stock(self, product_id, requested_quantity):
        """Check whether the requested quantity is available."""
        if not isinstance(requested_quantity, int) or isinstance(requested_quantity, bool):
            raise ValueError("Requested quantity must be an integer")

        if requested_quantity <= 0:
            raise ValueError("Requested quantity must be positive")

        product = self.get_product_by_id(product_id)

        return product["quantity"] >= requested_quantity
