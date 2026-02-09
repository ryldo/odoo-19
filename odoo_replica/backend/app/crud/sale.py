from sqlalchemy.orm import Session
from app.models.sale import SaleOrder, SaleOrderLine
from app.schemas.sale import SaleOrderCreate, SaleOrderUpdate
from datetime import datetime

def get_sale_order(db: Session, order_id: int):
    return db.query(SaleOrder).filter(SaleOrder.id == order_id).first()

def get_sale_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(SaleOrder).offset(skip).limit(limit).all()

def create_sale_order(db: Session, order: SaleOrderCreate):
    # Odoo Logic: Generate sequence name
    count = db.query(SaleOrder).count()
    name = f"SO{str(count + 1).zfill(3)}"
    
    db_order = SaleOrder(
        name=name,
        partner_id=order.partner_id,
        date_order=order.date_order or datetime.utcnow(),
        state=order.state
    )
    
    total_untaxed = 0
    for line in order.lines:
        subtotal = line.product_uom_qty * line.price_unit * (1 - (line.discount / 100))
        total_untaxed += subtotal
        db_line = SaleOrderLine(
            product_id=line.product_id,
            name=line.name,
            product_uom_qty=line.product_uom_qty,
            price_unit=line.price_unit,
            discount=line.discount,
            price_subtotal=subtotal
        )
        db_order.lines.append(db_line)
    
    db_order.amount_untaxed = total_untaxed
    db_order.amount_tax = total_untaxed * 0.15 # 15% Tax Mockup
    db_order.amount_total = db_order.amount_untaxed + db_order.amount_tax
    
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def action_confirm(db: Session, order_id: int):
    db_order = get_sale_order(db, order_id)
    if not db_order:
        return None
    db_order.state = "sale"
    db.commit()
    db.refresh(db_order)
    return db_order
