from app.core.base_model import Base
from sqlalchemy import create_engine
import os

# Use SQLite for demonstration if PostgreSQL is not available
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./odoo_replica.db")

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in SQLALCHEMY_DATABASE_URL else {}
)

def init_db():
    # Import all models to ensure they are registered with Base.metadata
    from app.models.partner import ResPartner
    from app.models.product import ProductTemplate, ProductProduct
    from app.models.sale import SaleOrder, SaleOrderLine
    from app.models.account import AccountJournal, AccountMove, AccountMoveLine
    
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully.")

if __name__ == "__main__":
    init_db()
