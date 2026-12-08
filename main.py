
from database.db_manager import DatabaseManager
from services.analytics import Analytics
from services.auth_manager import AuthManager
from gui.app import StockWiseApp
from services.inventory_manager import InventoryManager
from services.sales_manager import SalesManager
from services.supplier_manager import SupplierManager

def main():

    db = DatabaseManager("stockwise.db")
    #db = DatabaseManager("stockwise_test_fresh.db")

    auth_manager = AuthManager(db)
    analytics = Analytics(db)
    inventory_manager = InventoryManager(db)
    sales_manager = SalesManager(db, inventory_manager)
    supplier_manager = SupplierManager(db)

    app = StockWiseApp(
        analytics=analytics,
        auth_manager=auth_manager,
        inventory_manager=inventory_manager,
        sales_manager=sales_manager,
        supplier_manager=supplier_manager
    )

    app.mainloop()

    db.close()


if __name__ == "__main__":
    main()
