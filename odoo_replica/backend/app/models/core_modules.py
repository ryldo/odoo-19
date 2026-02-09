from sqlalchemy import Column, String, Integer, Numeric, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from app.core.base_model import Base, OdooBase
from datetime import datetime

class CrmLead(Base, OdooBase):
    name = Column(String(255), nullable=False) # Opportunity title
    partner_id = Column(Integer, ForeignKey("res_partner.id"))
    active = Column(Integer, default=1)
    type = Column(String(20), default="lead") # lead or opportunity
    priority = Column(String(20), default="0")
    probability = Column(Numeric(5, 2), default=0.0)
    expected_revenue = Column(Numeric(19, 4), default=0.0)
    stage_id = Column(Integer) # Simplified stage ID
    description = Column(Text)
    
    partner = relationship("ResPartner")

class PurchaseOrder(Base, OdooBase):
    name = Column(String(50), unique=True, nullable=False)
    partner_id = Column(Integer, ForeignKey("res_partner.id"), nullable=False)
    state = Column(String(20), default="draft")
    date_order = Column(DateTime, default=datetime.utcnow)
    amount_total = Column(Numeric(19, 4), default=0.0)
    
    lines = relationship("PurchaseOrderLine", back_populates="order", cascade="all, delete-orphan")

class PurchaseOrderLine(Base, OdooBase):
    order_id = Column(Integer, ForeignKey("purchase_order.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("product_product.id"), nullable=False)
    product_qty = Column(Numeric(19, 4), nullable=False)
    price_unit = Column(Numeric(19, 4), nullable=False)
    price_subtotal = Column(Numeric(19, 4))
    
    order = relationship("PurchaseOrder", back_populates="lines")

class PosSession(Base, OdooBase):
    name = Column(String(255))
    start_at = Column(DateTime, default=datetime.utcnow)
    stop_at = Column(DateTime)
    state = Column(String(20), default="opening_control")

class PosOrder(Base, OdooBase):
    name = Column(String(255))
    session_id = Column(Integer, ForeignKey("pos_session.id"))
    partner_id = Column(Integer, ForeignKey("res_partner.id"))
    amount_total = Column(Numeric(19, 4))
    
class StockPicking(Base, OdooBase):
    name = Column(String(50), unique=True)
    partner_id = Column(Integer, ForeignKey("res_partner.id"))
    picking_type = Column(String(20)) # incoming, outgoing, internal
    state = Column(String(20), default="draft")
    origin = Column(String(255))
    
    moves = relationship("StockMove", back_populates="picking", cascade="all, delete-orphan")

class StockMove(Base, OdooBase):
    picking_id = Column(Integer, ForeignKey("stock_picking.id"))
    product_id = Column(Integer, ForeignKey("product_product.id"))
    product_uom_qty = Column(Numeric(19, 4))
    state = Column(String(20), default="draft")
    
    picking = relationship("StockPicking", back_populates="moves")
