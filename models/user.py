
class User:
    VALID_ROLES = ("admin", "employee")

    def __init__(self, full_name, username, password_hash, role="employee"):
        self.__user_id = None
        self.full_name = full_name
        self.username = username
        self.password_hash = password_hash
        self.role = role

    @property
    def user_id(self):
        return self.__user_id

    def set_user_id(self, user_id):
        if self.__user_id is not None:
            raise ValueError("User ID has already been set.")

        if not isinstance(user_id, int) or isinstance(user_id, bool) or user_id <= 0:
            raise ValueError("User ID must be a positive integer.")

        self.__user_id = user_id

    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Full name cannot be empty.")

        self.__full_name = value.strip()

    @property
    def username(self):
        return self.__username

    @username.setter
    def username(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Username cannot be empty.")

        self.__username = value.strip()

    @property
    def password_hash(self):
        return self.__password_hash

    @password_hash.setter
    def password_hash(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Password hash cannot be empty.")

        self.__password_hash = value

    @property
    def role(self):
        return self.__role

    @role.setter
    def role(self, value):
        if not isinstance(value, str) or value not in self.VALID_ROLES:
            raise ValueError("Role must be 'admin' or 'employee'.")

        self.__role = value

    def __str__(self):
        return (
            f"User ID: {self.user_id}, "
            f"Name: {self.full_name}, "
            f"Username: {self.username}, "
            f"Role: {self.role}"
        )
