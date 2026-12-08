
import os

from database.db_manager import DatabaseManager
from services.auth_manager import AuthManager
from services.supplier_manager import SupplierManager
from models.supplier import Supplier


DB_NAME = "test_supplier_permissions.db"


def test_supplier_permissions():

    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)

    db = DatabaseManager(DB_NAME)
    auth = AuthManager(db)
    suppliers = SupplierManager(db)

    try:
        # Create users
        admin = auth.create_initial_admin(
            "Admin User", "admin", "admin12345"
        )

        employee = auth.create_employee(
            admin, "Employee One", "employee1", "employee123"
        )

        # Create supplier
        supplier = Supplier(
            "Tech Supplier",
            "01012345678",
            "tech@example.com",
            "Cairo"
        )

        # Admin can add supplier
        supplier_id = suppliers.add_supplier(supplier, admin)

        assert supplier_id is not None
        print("[PASS] Admin can add suppliers")

        # Employee cannot add supplier
        try:
            suppliers.add_supplier(
                Supplier(
                    "Another Supplier",
                    "01098765432",
                    "another@example.com",
                    "Alexandria"
                ),
                employee
            )
            assert False, "Employee should not add suppliers"
        except PermissionError:
            print("[PASS] Employee cannot add suppliers")

        # Employee can view suppliers
        all_suppliers = suppliers.get_all_suppliers()

        assert len(all_suppliers) == 1
        print("[PASS] Employee can view suppliers")

        # Employee cannot update supplier
        try:
            suppliers.update_supplier(
                supplier_id,
                "Updated Supplier",
                "01012345678",
                "updated@example.com",
                "Cairo",
                employee
            )
            assert False, "Employee should not update suppliers"
        except PermissionError:
            print("[PASS] Employee cannot update suppliers")

        # Admin can update supplier
        suppliers.update_supplier(
            supplier_id,
            "Updated Supplier",
            "01012345678",
            "updated@example.com",
            "Cairo",
            admin
        )

        updated = suppliers.get_supplier_by_id(supplier_id)

        assert updated["name"] == "Updated Supplier"
        print("[PASS] Admin can update suppliers")

        # Employee cannot delete supplier
        try:
            suppliers.delete_supplier(supplier_id, employee)
            assert False, "Employee should not delete suppliers"
        except PermissionError:
            print("[PASS] Employee cannot delete suppliers")

        # Admin can delete supplier
        suppliers.delete_supplier(supplier_id, admin)

        assert len(suppliers.get_all_suppliers()) == 0
        print("[PASS] Admin can delete suppliers")

        print("\nAll supplier permission tests passed!")

    finally:
        db.close()

        if os.path.exists(DB_NAME):
            os.remove(DB_NAME)


if __name__ == "__main__":
    test_supplier_permissions()
