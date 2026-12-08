
from database.db_manager import DatabaseManager
from services.supplier_manager import SupplierManager
from services.auth_manager import AuthManager
from models.supplier import Supplier


def test_supplier_manager(tmp_path):

    db_path = tmp_path / "test_supplier_manager.db"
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

        manager = SupplierManager(db)

        # Add supplier
        supplier = Supplier(
            "Tech Solutions",
            "+201001112233",
            "tech@gmail.com",
            "Cairo, Egypt"
        )

        supplier_id = manager.add_supplier(
            supplier,
            current_user
        )

        assert supplier_id is not None

        # Get all suppliers
        suppliers = manager.get_all_suppliers()
        assert len(suppliers) == 1

        # Search supplier
        found = manager.get_supplier_by_id(supplier_id)

        assert found["name"] == "Tech Solutions"

        # Update supplier
        manager.update_supplier(
            supplier_id,
            "Tech Solutions Updated",
            "+201001112233",
            "newtech@gmail.com",
            "Alexandria, Egypt",
            current_user
        )

        updated = manager.get_supplier_by_id(supplier_id)

        assert updated["name"] == "Tech Solutions Updated"
        assert updated["email"] == "newtech@gmail.com"

        # Delete supplier
        manager.delete_supplier(
            supplier_id,
            current_user
        )

        # Verify deletion
        try:
            manager.get_supplier_by_id(supplier_id)
            assert False, "Supplier should have been deleted"

        except ValueError:
            pass

    finally:
        db.close()
