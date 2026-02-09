from sqlalchemy.orm import Session
from app.models.partner import ResPartner
from app.models.product import ProductTemplate, ProductProduct
from app.models.sale import SaleOrder, SaleOrderLine
from app.models.account import AccountJournal
from app.crud.integration import action_confirm_with_integration
from app.core.database import SessionLocal, engine, Base
from datetime import datetime

def run_test_integration():
    db = SessionLocal()
    try:
        # 0. Ensure tables are created
        Base.metadata.create_all(bind=engine)

        # 1. Create Dummy Data
        # Partner
        partner = ResPartner(name="Integration Customer", email="test@integration.com")
        db.add(partner)
        
        # Product
        tmpl = ProductTemplate(name="Integrated Laptop", list_price=1000.0)
        db.add(tmpl)
        db.flush()
        
        product = ProductProduct(product_tmpl_id=tmpl.id, default_code="LAP-001")
        db.add(product)
        
        # Journal
        journal = AccountJournal(name="Customer Invoices", code="INV", type="sale")
        db.add(journal)
        db.flush()

        # 2. Create a Sale Order
        order = SaleOrder(
            name="SO-TEST-001",
            partner_id=partner.id,
            state='draft',
            amount_untaxed=1000.0,
            amount_tax=150.0,
            amount_total=1150.0
        )
        line = SaleOrderLine(
            product_id=product.id,
            product_uom_qty=1.0,
            price_unit=1000.0,
            price_subtotal=1000.0
        )
        order.lines.append(line)
        db.add(order)
        db.commit()
        db.refresh(order)

        print(f"--- STEP 1: Created Sale Order: {order.name} (State: {order.state}) ---")

        # 3. TRIGGER INTEGRATION (Confirm Order)
        print("--- STEP 2: Confirming Order to Trigger Integration... ---")
        result = action_confirm_with_integration(db, order.id)

        # 4. VERIFY RESULTS
        if result:
            print(f"SUCCESS: {result['status']}")
            print(f"Generated Delivery Order: {result['picking']}")
            print(f"Generated Draft Invoice: {result['invoice']}")
            
            # Final check in DB
            db.refresh(order)
            print(f"New Order State: {order.state}")
        else:
            print("FAILED: Integration logic did not return results.")

    except Exception as e:
        print(f"ERROR DURING TEST: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    run_test_integration()
