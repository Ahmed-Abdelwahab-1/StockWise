
import hashlib
import hmac
import os

from models.user import User


class AuthManager:

    ITERATIONS = 600_000

    def __init__(self, db):
        self.__db = db

    def has_users(self):
        return self.__db.get_users_count() > 0

    # ---------------- Password Hashing ----------------

    def _hash_password(self, password):

        if not isinstance(password, str) or len(password) < 8:
            raise ValueError(
                "Password must contain at least 8 characters."
            )

        salt = os.urandom(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            self.ITERATIONS
        )

        return (
            f"pbkdf2_sha256${self.ITERATIONS}"
            f"${salt.hex()}${password_hash.hex()}"
        )

    # ---------------- Password Verification ----------------

    def _verify_password(self, password, stored_hash):

        try:
            algorithm, iterations, salt, original_hash = (
                stored_hash.split("$")
            )

            if algorithm != "pbkdf2_sha256":
                return False

            iterations = int(iterations)
            salt = bytes.fromhex(salt)

            new_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                salt,
                iterations
            )

            return hmac.compare_digest(
                new_hash.hex(),
                original_hash
            )

        except (ValueError, TypeError, AttributeError):
            return False

    # ---------------- Create Initial Admin ----------------

    def create_initial_admin(
        self, full_name, username, password
    ):

        if self.__db.get_users_count() > 0:
            raise ValueError(
                "An admin account has already been created."
            )

        password_hash = self._hash_password(password)

        user = User(
            full_name,
            username,
            password_hash,
            "admin"
        )

        user_id = self.__db.add_user(user)
        user.set_user_id(user_id)

        return user

    # ---------------- Create Employee ----------------

    def create_employee(
        self, current_user, full_name, username, password
    ):

        if not isinstance(current_user, User):
            raise PermissionError("Invalid user.")

        if current_user.role != "admin":
            raise PermissionError(
                "Only admins can create employees."
            )

        password_hash = self._hash_password(password)

        user = User(
            full_name,
            username,
            password_hash,
            "employee"
        )

        user_id = self.__db.add_user(user)
        user.set_user_id(user_id)

        return user

    # ---------------- Login ----------------

    def login(self, username, password):

        if not isinstance(username, str) or not isinstance(password, str):
            return None

        user_data = self.__db.get_user_by_username(username)

        if user_data is None:
            return None

        if not self._verify_password(
            password,
            user_data["password_hash"]
        ):
            return None

        user = User(
            user_data["full_name"],
            user_data["username"],
            user_data["password_hash"],
            user_data["role"]
        )

        user.set_user_id(user_data["user_id"])

        return user
    
    def get_all_employees(self, current_user):

        if not isinstance(current_user, User):
            raise TypeError("Invalid user.")

        if current_user.role != "admin":
            raise PermissionError(
                "Only admins can view employees."
            )

        return self.__db.get_all_employees()
