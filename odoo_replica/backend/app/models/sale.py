from sqlalchemy import Column, String, Integer, Numeric, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.core.base_model import Base, OdooBase
from datetime import datetime

class SaleOrder(Base, OdooBase):
    name = Column(String(50), unique=True, nullable=False)
    partner_id = Column(Integer, ForeignKey("res_partner.id"), nullable=False)
    date_order = Column(DateTime, default=datetime.utcnow)
    state = Column(String(20), default="draft")
    amount_untaxed = Column(Numeric(19, 4), default=0.0)
    amount_tax = Column(Numeric(19, 4), default=0.0)
    amount_total = Column(Numeric(19, 4), default=0.0)
    
    lines = relationship("SaleOrderLine", back_populates="order", cascade="all, delete-orphan")

class SaleOrderLine(Base, OdooBase):
    order_id = Column(Integer, ForeignKey("sale_order.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("product_product.id"), nullable=False)
    name = Column(String)
    product_uom_qty = Column(Numeric(19, 4), nullable=False)
    price_unit = Column(Numeric(19, 4), nullable=False)
    discount = Column(Numeric(19, 4), default=0.0)
    price_subtotal = Column(Numeric(19, 4))
    
    order = relationship("SaleOrder", back_populates="lines")
