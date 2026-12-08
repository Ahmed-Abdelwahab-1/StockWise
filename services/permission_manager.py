
from models.user import User


class PermissionManager:

    PERMISSIONS = {
        "admin": {
            "view_dashboard",
            "view_products",
            "add_products",
            "edit_products",
            "delete_products",
            "adjust_stock",
            "complete_sales",
            "view_all_sales",
            "view_own_sales",
            "manage_suppliers",
            "view_analytics",
            "manage_employees"
        },

        "employee": {
            "view_dashboard",
            "view_products",
            "complete_sales",
            "view_own_sales"
        }
    }

    @staticmethod
    def has_permission(user, permission):

        if not isinstance(user, User):
            return False

        user_permissions = PermissionManager.PERMISSIONS.get(
            user.role, set()
        )

        return permission in user_permissions

    @staticmethod
    def check_permission(user, permission):

        if not PermissionManager.has_permission(user, permission):
            raise PermissionError(
                f"User does not have permission: {permission}"
            )
