
from database.db_manager import DatabaseManager


class Analytics:

    def __init__(self, db: DatabaseManager):
        self.__db = db

    def get_total_revenue(self):
        query = """
            SELECT COALESCE(SUM(total_amount), 0) AS total_revenue
            FROM Sales
        """

        result = self.__db.fetch_one(query)
        return result["total_revenue"]

    def get_total_sales(self):
        query = """
            SELECT COUNT(*) AS total_sales
            FROM Sales
        """

        result = self.__db.fetch_one(query)
        return result["total_sales"]

    def get_total_products(self):
        query = """
            SELECT COUNT(*) AS total_products
            FROM Products
        """

        result = self.__db.fetch_one(query)
        return result["total_products"]

    def get_inventory_value(self):
        query = """
            SELECT COALESCE(SUM(price * quantity), 0)
            AS inventory_value
            FROM Products
        """

        result = self.__db.fetch_one(query)
        return result["inventory_value"]

    def get_low_stock_products(self, threshold=5):
        if not isinstance(threshold, int) or isinstance(threshold, bool):
            raise ValueError("Threshold must be an integer")

        if threshold < 0:
            raise ValueError("Threshold cannot be negative")

        query = """
            SELECT *
            FROM Products
            WHERE quantity <= ?
            ORDER BY quantity ASC
        """

        return self.__db.fetch_all(query, (threshold,))

    
    def get_best_selling_products(self, limit=5):
        if not isinstance(limit, int) or isinstance(limit, bool) or limit <= 0:
            raise ValueError("Limit must be a positive integer")

        query = """
            SELECT
                p.product_id,
                p.name,
                SUM(si.quantity) AS total_quantity_sold,
                SUM(si.subtotal) AS total_revenue
            FROM Sale_Items si
            JOIN Products p
                ON si.product_id = p.product_id
            GROUP BY p.product_id, p.name
            ORDER BY total_quantity_sold DESC
            LIMIT ?
        """

        return self.__db.fetch_all(query, (limit,))

    def get_sales_statistics(self):
        query = """
            SELECT
                DATE(sale_date) AS sale_day,
                COUNT(*) AS total_sales,
                SUM(total_amount) AS total_revenue
            FROM Sales
            GROUP BY DATE(sale_date)
            ORDER BY sale_day ASC
        """

        return self.__db.fetch_all(query)

    def get_sales_by_category(self):
        query = """
            SELECT
                p.category,
                SUM(si.quantity) AS total_quantity_sold,
                SUM(si.subtotal) AS total_revenue
            FROM Sale_Items si
            JOIN Products p
                ON si.product_id = p.product_id
            GROUP BY p.category
            ORDER BY total_revenue DESC
        """

        return self.__db.fetch_all(query)

