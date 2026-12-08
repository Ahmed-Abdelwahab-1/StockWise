from abc import ABC, abstractmethod
from datetime import datetime


class Product(ABC):

    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category


    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Product name cannot be empty")

        self.__name = value.strip()

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Price must be a number")

        if value < 0:
            raise ValueError("Price cannot be negative")

        self.__price = float(value)

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, int):
            raise ValueError("Quantity must be an integer")

        if value < 0:
            raise ValueError("Quantity cannot be negative")

        self.__quantity = value

    @property
    def category(self):
        return self.__category

    @category.setter
    def category(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError('Category cannot be empty')

        self.__category = value.strip()

    @abstractmethod 
    def get_product_type(self):
        pass

    def get_total_value(self):
        return self.price * self.quantity


    def __str__(self):
        return (
            f"{self.name} | "
            f"Price: {self.price} | "
            f"Quantity: {self.quantity} | "
            f"Type: {self.get_product_type()}"
        )


class RegularProduct(Product):
     
     def get_product_type(self):
        return "Regular"

class PerishableProduct(Product):

    def __init__(self, name, price, quantity, category, expiry_date):
        super().__init__(name, price, quantity, category)
        self.expiry_date = expiry_date

    def get_product_type(self):
        return "perishable"

    @property
    def expiry_date(self):
        return self.__expiry_date

    @expiry_date.setter
    def expiry_date(self, date):
        if not isinstance(date, str) or not date.strip():
            raise ValueError("Expiry date cannot be empty")

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Expiry date must be in YYYY-MM-DD format")

        self.__expiry_date = date.strip()

    def __str__(self):
        return super().__str__() + f" | Expiry: {self.expiry_date}"




