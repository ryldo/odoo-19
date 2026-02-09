from sqlalchemy.orm import Session
from app.models.sale import SaleOrder
from app.models.core_modules import StockPicking, StockMove
from app.models.account import AccountMove, AccountMoveLine, AccountJournal
from datetime import datetime

def action_confirm_with_integration(db: Session, order_id: int):
    # 1. Get the Sale Order
    db_order = db.query(SaleOrder).filter(SaleOrder.id == order_id).first()
    if not db_order or db_order.state != 'draft':
        return None

    # 2. Confirm the Sale Order
    db_order.state = 'sale'

    # 3. INTEGRATION: Create Stock Picking (Delivery Order)
    # Odoo Logic: Confirming a sale generates a delivery document
    picking_count = db.query(StockPicking).count()
    picking_name = f"WH/OUT/{str(picking_count + 1).zfill(5)}"
    
    db_picking = StockPicking(
        name=picking_name,
        partner_id=db_order.partner_id,
        picking_type='outgoing',
        origin=db_order.name,
        state='confirmed'
    )
    
    for line in db_order.lines:
        db_move = StockMove(
            product_id=line.product_id,
            product_uom_qty=line.product_uom_qty,
            state='confirmed'
        )
        db_picking.moves.append(db_move)
    
    db.add(db_picking)

    # 4. INTEGRATION: Create Account Move (Draft Invoice)
    # Odoo Logic: Often a draft invoice is prepared or linked
    invoice_count = db.query(AccountMove).count()
    invoice_name = f"INV/{datetime.now().year}/{str(invoice_count + 1).zfill(4)}"
    
    # Get a Sale Journal
    sale_journal = db.query(AccountJournal).filter(AccountJournal.type == 'sale').first()
    
    db_invoice = AccountMove(
        name=invoice_name,
        move_type='out_invoice',
        state='draft',
        date=datetime.now().date(),
        partner_id=db_order.partner_id,
        journal_id=sale_journal.id if sale_journal else None,
        amount_total=db_order.amount_total
    )
    
    for line in db_order.lines:
        db_inv_line = AccountMoveLine(
            name=line.name or f"Product {line.product_id}",
            product_id=line.product_id,
            debit=line.price_subtotal,
            credit=0.0
        )
        db_invoice.lines.append(db_inv_line)
        
    db.add(db_invoice)

    db.commit()
    db.refresh(db_order)
    
    return {
        "order": db_order.name,
        "picking": picking_name,
        "invoice": invoice_name,
        "status": "Success - Integrated"
    }
