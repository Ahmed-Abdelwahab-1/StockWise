
import re

class Supplier:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Supplier name cannot be empty")

        self.__name = value.strip()

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Phone cannot be empty")

        if not re.fullmatch(r"\+?[0-9\s\-()]{7,20}", value.strip()):
            raise ValueError("Invalid phone number")

        self.__phone = value.strip()

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Email cannot be empty")

        pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

        if not re.fullmatch(pattern, value.strip()):
            raise ValueError("Invalid email address")

        self.__email = value.strip()

    @property
    def address(self):
        return self.__address

    @address.setter
    def address(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Address cannot be empty")

        self.__address = value.strip()

    def __str__(self):
        return (
            f"Supplier: {self.name} | "
            f"Phone: {self.phone} | "
            f"Email: {self.email} | "
            f"Address: {self.address}"
        )
