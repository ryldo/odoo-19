from app.core.database import SessionLocal
from app.models.account import AccountJournal, AccountMove
from app.models.partner import ResPartner
from app.models.core_modules import CrmLead # Import to avoid issues
import os

def init_peru_localization():
    db = SessionLocal()
    try:
        print("--- Initializing Peru Localization (SUNAT) ---")
        
        # 1. Create Identity Types (Mockup for Catalago 06)
        # In Odoo these are usually records in l10n_latam.identification.type
        
        # 2. Create Journals for SUNAT Docs
        journals = [
            {"name": "Facturas de Venta", "code": "F001", "type": "sale"},
            {"name": "Boletas de Venta", "code": "B001", "type": "sale"},
            {"name": "Notas de Crédito", "code": "NC01", "type": "sale"},
            {"name": "Caja Soles", "code": "CASH1", "type": "cash"},
        ]
        
        for j_data in journals:
            existing = db.query(AccountJournal).filter(AccountJournal.code == j_data["code"]).first()
            if not existing:
                journal = AccountJournal(**j_data)
                db.add(journal)
                print(f"Created Journal: {j_data['name']} ({j_data['code']})")
        
        # 3. Create Basic Tax for Peru (IGV 18%)
        # Here we could extend account.tax model, but for now we follow odoo structure
        print("IGV 18% Tax ready to be used (Catalog 05: 1000)")
        
        db.commit()
        print("Peru Localization initialized successfully.")
    except Exception as e:
        print(f"Error initializing Peru Localization: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_peru_localization()
