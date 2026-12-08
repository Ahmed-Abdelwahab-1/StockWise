from datetime import datetime

class SaleItem:

    def __init__(self, product_id, product_name, quantity, unit_price):
        if not isinstance(product_id, int) or isinstance(product_id, bool) or product_id <= 0:
            raise ValueError("Invalid product ID")

        if not isinstance(product_name, str) or not product_name.strip():
            raise ValueError("Product name cannot be empty")

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        if not isinstance(unit_price, (int, float)) or isinstance(unit_price, bool) or unit_price < 0:
            raise ValueError("Unit price must be a non-negative number")

        self.__product_id = product_id
        self.__product_name = product_name.strip()
        self.__quantity = quantity
        self.__unit_price = float(unit_price)

    @property
    def product_id(self):
        return self.__product_id

    @property
    def product_name(self):
        return self.__product_name

    @property
    def quantity(self):
        return self.__quantity

    @property
    def unit_price(self):
        return self.__unit_price

    @property
    def subtotal(self):
        return self.__quantity * self.__unit_price

    def __str__(self):
        return (
            f"{self.product_name} | "
            f"Quantity: {self.quantity} | "
            f"Unit Price: {self.unit_price:.2f} | "
            f"Subtotal: {self.subtotal:.2f}"
        )


class Sale:
    def __init__(self, items=None):
        self.__sale_id = None
        self.__sale_date = datetime.now()
        self.__items = []

        if items is not None:
            for item in items:
                self.add_item(item)

    @property
    def sale_id(self):
        return self.__sale_id

    @property
    def sale_date(self):
        return self.__sale_date

    @property
    def items(self):
        return tuple(self.__items)

    @property
    def total_amount(self):
        return sum(item.subtotal for item in self.__items)

    def set_sale_id(self, sale_id):
        if self.__sale_id is not None:
            raise ValueError("Sale ID has already been assigned")

        if not isinstance(sale_id, int) or isinstance(sale_id, bool) or sale_id <= 0:
            raise ValueError("Invalid Sale ID")

        self.__sale_id = sale_id

    def add_item(self, item):
        if not isinstance(item, SaleItem):
            raise TypeError("Expected a SaleItem object")

        for existing_item in self.__items:

            if existing_item.product_id == item.product_id:

                new_quantity = existing_item.quantity + item.quantity

                updated_item = SaleItem(
                    product_id=existing_item.product_id,
                    product_name=existing_item.product_name,
                    quantity=new_quantity,
                    unit_price=existing_item.unit_price
                )

                self.__items.remove(existing_item)
                self.__items.append(updated_item)

                return

        self.__items.append(item)

    def remove_item(self, product_id):
        for item in self.__items:
            if item.product_id == product_id:
                self.__items.remove(item)
                return True

        return False

    def update_item_quantity(self, product_id, new_quantity):

        if isinstance(new_quantity, bool) or not isinstance(new_quantity, int):
            raise TypeError("Quantity must be an integer")

        if new_quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        for item in self.__items:

            if item.product_id == product_id:

                updated_item = SaleItem(
                    product_id=item.product_id,
                    product_name=item.product_name,
                    quantity=new_quantity,
                    unit_price=item.unit_price
                )

                index = self.__items.index(item)
                self.__items[index] = updated_item

                return True

        return False

    def __str__(self):
        return (
            f"Sale Date: {self.sale_date.strftime('%Y-%m-%d %H:%M:%S')} | "
            f"Items: {len(self.items)} | "
            f"Total: {self.total_amount:.2f}"
        )

        