
from database.db_manager import DatabaseManager
from models.supplier import Supplier
from services.permission_manager import PermissionManager

class SupplierManager:
    def __init__(self, db: DatabaseManager):
        self.__db = db

    def _check_permission(self, current_user):
        PermissionManager.check_permission(
            current_user,
            "manage_suppliers"
        )

    def add_supplier(self, supplier: Supplier, current_user):
        """Add a new supplier to the database."""

        self._check_permission(current_user)

        if not isinstance(supplier, Supplier):
            raise TypeError("Expected a Supplier object")

        return self.__db.add_supplier(
            supplier.name,
            supplier.phone,
            supplier.email,
            supplier.address
        )

    def get_all_suppliers(self):
        """Return all suppliers."""
        return self.__db.get_suppliers()

    def get_supplier_by_id(self, supplier_id):
        """Find a supplier using its ID."""
        if not isinstance(supplier_id, int) or isinstance(supplier_id, bool) or supplier_id <= 0:
            raise ValueError("Invalid supplier ID")

        suppliers = self.__db.get_suppliers()

        for supplier in suppliers:
            if supplier["supplier_id"] == supplier_id:
                return supplier

        raise ValueError("Supplier not found")

    def update_supplier(
        self, supplier_id, name, phone, email, address, current_user
    ):
        """Update supplier information."""

        self._check_permission(current_user)

        self.get_supplier_by_id(supplier_id)

        supplier = Supplier(name, phone, email, address)

        return self.__db.execute_query(
            """
            UPDATE Suppliers
            SET name = ?, phone = ?, email = ?, address = ?
            WHERE supplier_id = ?
            """,
            (
                supplier.name,
                supplier.phone,
                supplier.email,
                supplier.address,
                supplier_id
            )
        )

    def delete_supplier(self, supplier_id, current_user):
        """Delete a supplier."""

        self._check_permission(current_user)

        self.get_supplier_by_id(supplier_id)

        return self.__db.execute_query(
            "DELETE FROM Suppliers WHERE supplier_id = ?",
            (supplier_id,)
        )
