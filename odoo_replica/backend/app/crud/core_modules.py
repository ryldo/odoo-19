from sqlalchemy.orm import Session
from app.models.core_modules import CrmLead, PurchaseOrder, PurchaseOrderLine, StockPicking, StockMove
from app.schemas.core_modules import LeadCreate, PurchaseOrderCreate
from datetime import datetime

# CRM
def create_lead(db: Session, lead: LeadCreate):
    db_lead = CrmLead(**lead.dict())
    db.add(db_lead)
    db.commit()
    db.refresh(db_lead)
    return db_lead

def get_leads(db: Session):
    return db.query(CrmLead).all()

# Purchases
def create_purchase_order(db: Session, order: PurchaseOrderCreate):
    count = db.query(PurchaseOrder).count()
    name = f"PO{str(count + 1).zfill(3)}"
    
    db_order = PurchaseOrder(
        name=name,
        partner_id=order.partner_id,
        state=order.state
    )
    
    total = 0
    for line in order.lines:
        subtotal = line.product_qty * line.price_unit
        total += subtotal
        db_line = PurchaseOrderLine(
            product_id=line.product_id,
            product_qty=line.product_qty,
            price_unit=line.price_unit,
            price_subtotal=subtotal
        )
        db_order.lines.append(db_line)
    
    db_order.amount_total = total
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_purchase_orders(db: Session):
    return db.query(PurchaseOrder).all()

# Stock (Picking)
def create_picking(db: Session, partner_id: int, picking_type: str, origin: str, lines: list):
    count = db.query(StockPicking).count()
    name = f"WH/{picking_type.upper()[:3]}/{str(count + 1).zfill(3)}"
    
    db_picking = StockPicking(
        name=name,
        partner_id=partner_id,
        picking_type=picking_type,
        origin=origin,
        state="assigned"
    )
    
    for line in lines:
        db_move = StockMove(
            product_id=line['product_id'],
            product_uom_qty=line['qty'],
            state="assigned"
        )
        db_picking.moves.append(db_move)
        
    db.add(db_picking)
    db.commit()
    db.refresh(db_picking)
    return db_picking
