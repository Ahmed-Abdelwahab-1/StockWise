
import pytest

from database.db_manager import DatabaseManager
from services.auth_manager import AuthManager


def test_authentication(tmp_path):

    db_path = tmp_path / "test_auth.db"
    db = DatabaseManager(str(db_path))

    try:
        auth = AuthManager(db)

        # 1. Create initial admin
        admin = auth.create_initial_admin(
            "Ahmed Mohamed",
            "ahmed",
            "Ahmed123"
        )

        assert admin.user_id == 1
        assert admin.role == "admin"

        # 2. Login with correct credentials
        logged_user = auth.login("ahmed", "Ahmed123")

        assert logged_user is not None
        assert logged_user.username == "ahmed"

        # 3. Reject wrong password
        result = auth.login("ahmed", "Wrong123")

        assert result is None

        # 4. Reject unknown username
        result = auth.login("unknown", "Ahmed123")

        assert result is None

        # 5. Create employee
        employee = auth.create_employee(
            admin,
            "Mohamed Ali",
            "mohamed",
            "Mohamed123"
        )

        assert employee.user_id == 2
        assert employee.role == "employee"

        # 6. Employee cannot create another employee
        with pytest.raises(PermissionError):
            auth.create_employee(
                employee,
                "Another Employee",
                "another",
                "Another123"
            )

        # 7. Cannot create another initial admin
        with pytest.raises(ValueError):
            auth.create_initial_admin(
                "Another Admin",
                "admin2",
                "Admin12345"
            )

        # 8. Reject short password
        with pytest.raises(ValueError):
            auth.create_employee(
                admin,
                "Test User",
                "test",
                "123"
            )

    finally:
        db.close()
