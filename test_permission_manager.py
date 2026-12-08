
from models.user import User
from services.permission_manager import PermissionManager


admin = User(
    "Ahmed",
    "ahmed",
    "sample_hash",
    "admin"
)

employee = User(
    "Mohamed",
    "mohamed",
    "sample_hash",
    "employee"
)


def test_permissions():

    # Admin permissions
    assert PermissionManager.has_permission(
        admin, "manage_employees"
    )

    assert PermissionManager.has_permission(
        admin, "delete_products"
    )

    print("[PASS] Admin permissions")

    # Employee allowed permissions
    assert PermissionManager.has_permission(
        employee, "view_products"
    )

    assert PermissionManager.has_permission(
        employee, "complete_sales"
    )

    print("[PASS] Employee allowed permissions")

    # Employee restricted permissions
    assert not PermissionManager.has_permission(
        employee, "delete_products"
    )

    assert not PermissionManager.has_permission(
        employee, "view_analytics"
    )

    assert not PermissionManager.has_permission(
        employee, "manage_employees"
    )

    print("[PASS] Employee restricted permissions")

    # Invalid user
    assert not PermissionManager.has_permission(
        "ahmed", "view_products"
    )

    print("[PASS] Invalid user validation")

    # Permission exception
    try:
        PermissionManager.check_permission(
            employee, "manage_employees"
        )
        assert False

    except PermissionError:
        print("[PASS] Permission error handling")


if __name__ == "__main__":

    print("===== PERMISSION TESTS =====\n")

    test_permissions()

    print("\nAll permission tests passed!")
