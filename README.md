# StockWise - Inventory Management System

StockWise is a desktop-based Inventory and Sales Management System developed using Python, CustomTkinter, and SQLite.

The system helps businesses manage products, suppliers, sales transactions, employees, and inventory analytics through a modern graphical user interface.

## Features

### 1. Dashboard
- Overview of total products.
- Total sales and revenue.
- Inventory value.
- Visual sales analytics.

### 2. Product Management
- Add, update, and delete products.
- Manage regular and perishable products.
- Track product quantities.
- Search and filter products.
- Sort products by different criteria.

### 3. Supplier Management
- Add and manage suppliers.
- Update supplier information.
- Delete suppliers.

### 4. Sales Management
- Create sales transactions.
- Add multiple products to a sale.
- Calculate total sale amount.
- Automatically update inventory quantities.
- View sales history.

### 5. Employee Management
- Create employee accounts.
- Secure login system.
- Role-Based Access Control (RBAC).
- Separate Admin and Employee permissions.

### 6. Analytics
- Total revenue.
- Total sales.
- Inventory value.
- Best-selling products.
- Low-stock products.
- Sales statistics and charts.

## Technologies Used
- Python 3.11
- CustomTkinter
- SQLite
- Matplotlib
- NumPy
- Pytest

## Project Structure

```text
StockWise/
│
├── database/
│   └── db_manager.py
│
├── gui/
│   ├── app.py
│   ├── dashboard.py
│   ├── products.py
│   ├── sales.py
│   ├── suppliers.py
│   ├── employees.py
│   ├── analytics.py
│   └── login.py
│
├── models/
│   ├── product.py
│   ├── sales.py
│   ├── supplier.py
│   └── user.py
│
├── services/
│   ├── analytics.py
│   ├── auth_manager.py
│   ├── inventory_manager.py
│   ├── permission_manager.py
│   ├── sales_manager.py
│   └── supplier_manager.py
│
├── assets/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ahmed-Abdelwahab-1/StockWise.git
cd StockWise
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python main.py
```

On the first launch, the application automatically creates the SQLite database and initializes the required tables.

If no user accounts exist, the application displays an initial setup screen where you can create the Administrator account.

## Run Tests

Run the automated test suite using:

```bash
python -m pytest -v
```

## Database

- StockWise uses SQLite for local data storage.
- The database and required tables are created automatically.
- No manual database setup is required.
- The local database file is excluded from version control.

## Security

- Password hashing using PBKDF2-HMAC-SHA256.
- Role-Based Access Control (RBAC).
- Separate Admin and Employee permissions.
- Database transaction handling with rollback on failure.

## Testing

The project includes automated tests for:

- Product validation.
- Supplier validation.
- Inventory operations.
- Sales operations.
- Authentication.
- Permissions.
- Analytics.
- Transaction rollback.

**All 29 automated tests passed successfully.**

## Author

Developed as a Python Object-Oriented Programming project.
