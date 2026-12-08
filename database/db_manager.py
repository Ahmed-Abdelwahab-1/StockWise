
import sqlite3


class DatabaseManager:

    def __init__(self, db_name="stockwise.db"):
        self.db_name = db_name
        self.connection = None

        self.connect()
        self.create_tables()

    # ---------------- Connection ----------------

    def connect(self):
        try:
            self.connection = sqlite3.connect(self.db_name)

            # Enable Foreign Keys
            self.connection.execute("PRAGMA foreign_keys = ON")

            # Return rows as dictionaries-like objects
            self.connection.row_factory = sqlite3.Row

            return self.connection

        except sqlite3.Error as error:
            raise RuntimeError(f"Database connection failed: {error}")

    # ---------------- Create Tables ----------------

   
    def create_tables(self):

        query = """
        CREATE TABLE IF NOT EXISTS Suppliers (
            supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            address TEXT
        );

        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL
                CHECK(role IN ('admin', 'employee')),
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS Products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL CHECK(price >= 0),
            quantity INTEGER NOT NULL CHECK(quantity >= 0),
            category TEXT NOT NULL,
            product_type TEXT NOT NULL,
            expiry_date TEXT,
            supplier_id INTEGER,

            FOREIGN KEY (supplier_id)
            REFERENCES Suppliers(supplier_id)
            ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS Sales (
            sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_date TEXT NOT NULL,
            total_amount REAL NOT NULL CHECK(total_amount >= 0),
            employee_id INTEGER,

            FOREIGN KEY (employee_id)
            REFERENCES Users(user_id)
            ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS Sale_Items (
            item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL CHECK(quantity > 0),
            unit_price REAL NOT NULL CHECK(unit_price >= 0),
            subtotal REAL NOT NULL CHECK(subtotal >= 0),

            FOREIGN KEY (sale_id)
            REFERENCES Sales(sale_id)
            ON DELETE CASCADE,

            FOREIGN KEY (product_id)
            REFERENCES Products(product_id)
            ON DELETE RESTRICT
        );
        """

        try:
            self.connection.executescript(query)

            # Migration for existing databases
            columns = self.fetch_all("PRAGMA table_info(Sales)")

            column_names = [column["name"] for column in columns]

            if "employee_id" not in column_names:

                self.connection.execute("""
                    ALTER TABLE Sales
                    ADD COLUMN employee_id INTEGER
                    REFERENCES Users(user_id)
                    ON DELETE SET NULL
                """)

            self.connection.commit()

        except sqlite3.Error as error:
            self.connection.rollback()
            raise RuntimeError(
                f"Table creation failed: {error}"
            )

    # ---------------- Insert / Update / Delete ----------------

    def execute_query(self, query, parameters=()):
        try:
            cursor = self.connection.execute(query, parameters)
            self.connection.commit()

            return cursor.lastrowid

        except sqlite3.Error as error:
            self.connection.rollback()
            raise RuntimeError(f"Database operation failed: {error}")

    # ---------------- Fetch Data ----------------

    def fetch_all(self, query, parameters=()):
        try:
            cursor = self.connection.execute(query, parameters)
            return cursor.fetchall()

        except sqlite3.Error as error:
            raise RuntimeError(f"Data retrieval failed: {error}")

    def fetch_one(self, query, parameters=()):
        try:
            cursor = self.connection.execute(query, parameters)
            return cursor.fetchone()

        except sqlite3.Error as error:
            raise RuntimeError(f"Data retrieval failed: {error}")

    # ---------------- Product Operations ----------------

    def add_product(self, product, supplier_id=None):

        query = """
        INSERT INTO Products
        (name, price, quantity, category, product_type,
         expiry_date, supplier_id)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        expiry_date = getattr(product, "expiry_date", None)

        return self.execute_query(
            query,
            (
                product.name,
                product.price,
                product.quantity,
                product.category,
                product.get_product_type(),
                expiry_date,
                supplier_id
            )
        )

   
    def get_products(self):

        query = """
        SELECT
            Products.*,
            Suppliers.name AS supplier_name
        FROM Products
        LEFT JOIN Suppliers
            ON Products.supplier_id = Suppliers.supplier_id
        ORDER BY Products.product_id
        """

        return self.fetch_all(query)

    def get_product(self, product_id):

        query = """
        SELECT * FROM Products
        WHERE product_id = ?
        """

        return self.fetch_one(query, (product_id,))

   
    def update_product(
        self,
        product_id,
        name,
        price,
        quantity,
        category,
        supplier_id=None
    ):

        query = """
        UPDATE Products
        SET name = ?,
            price = ?,
            quantity = ?,
            category = ?,
            supplier_id = ?
        WHERE product_id = ?
        """

        return self.execute_query(
            query,
            (name, price, quantity, category, supplier_id, product_id)
        )


    def delete_product(self, product_id):

        query = """
        DELETE FROM Products
        WHERE product_id = ?
        """

        return self.execute_query(query, (product_id,))

    # ---------------- Supplier Operations ----------------

    def add_supplier(self, name, phone=None,
                     email=None, address=None):

        query = """
        INSERT INTO Suppliers (name, phone, email, address)
        VALUES (?, ?, ?, ?)
        """

        return self.execute_query(
            query,
            (name, phone, email, address)
        )

    def get_suppliers(self):

        query = "SELECT * FROM Suppliers ORDER BY supplier_id"

        return self.fetch_all(query)

    
    # ---------------- User Operations ----------------

    def add_user(self, user):

        query = """
        INSERT INTO Users
        (full_name, username, password_hash, role)
        VALUES (?, ?, ?, ?)
        """

        return self.execute_query(
            query,
            (
                user.full_name,
                user.username,
                user.password_hash,
                user.role
            )
        )

    def get_user_by_username(self, username):

        query = """
        SELECT *
        FROM Users
        WHERE username = ?
        """

        return self.fetch_one(query, (username,))

    def get_users_count(self):

        query = """
        SELECT COUNT(*) AS total
        FROM Users
        """

        result = self.fetch_one(query)

        return result["total"]


    def get_all_employees(self):
        query = """
            SELECT user_id, full_name, username, role
            FROM Users
            WHERE role = ?
            ORDER BY user_id DESC
        """

        return self.fetch_all(query, ("employee",))


    # ---------------- Close Connection ----------------

    def close(self):

        if self.connection:
            self.connection.close()
            self.connection = None

    
    
    def save_sale_transaction(self, sale, employee_id=None):

        conn = self.connection

        if conn is None:
            conn = self.connect()

        try:
            conn.execute("BEGIN")

            # 1. Insert sale with employee ID
            cursor = conn.execute(
                """
                INSERT INTO Sales
                (sale_date, total_amount, employee_id)
                VALUES (?, ?, ?)
                """,
                (
                    sale.sale_date.isoformat(),
                    sale.total_amount,
                    employee_id
                )
            )

            sale_id = cursor.lastrowid

            # 2. Process sale items
            for item in sale.items:

                product = conn.execute(
                    """
                    SELECT quantity
                    FROM Products
                    WHERE product_id = ?
                    """,
                    (item.product_id,)
                ).fetchone()

                if product is None:
                    raise ValueError(
                        f"Product {item.product_id} not found"
                    )

                if product["quantity"] < item.quantity:
                    raise ValueError(
                        f"Insufficient stock for {item.product_name}"
                    )

                conn.execute(
                    """
                    INSERT INTO Sale_Items
                    (sale_id, product_id, quantity, unit_price, subtotal)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        sale_id,
                        item.product_id,
                        item.quantity,
                        item.unit_price,
                        item.subtotal
                    )
                )

                # Deduct stock
                conn.execute(
                    """
                    UPDATE Products
                    SET quantity = quantity - ?
                    WHERE product_id = ?
                    """,
                    (item.quantity, item.product_id)
                )

            conn.commit()

            return sale_id

        except Exception:
            conn.rollback()
            raise
