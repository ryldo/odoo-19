from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from decimal import Decimal

class SaleOrderLineBase(BaseModel):
    product_id: int
    name: Optional[str] = None
    product_uom_qty: Decimal
    price_unit: Decimal
    discount: Decimal = 0.0

class SaleOrderLineCreate(SaleOrderLineBase):
    pass

class SaleOrderLine(SaleOrderLineBase):
    id: int
    order_id: int
    price_subtotal: Optional[Decimal] = None

    class Config:
        from_attributes = True

class SaleOrderBase(BaseModel):
    partner_id: int
    date_order: Optional[datetime] = None
    state: str = "draft"

class SaleOrderCreate(SaleOrderBase):
    lines: List[SaleOrderLineCreate]

class SaleOrderUpdate(SaleOrderBase):
    partner_id: Optional[int] = None

class SaleOrder(SaleOrderBase):
    id: int
    name: str
    amount_untaxed: Decimal
    amount_tax: Decimal
    amount_total: Decimal
    lines: List[SaleOrderLine]
    create_date: datetime
    write_date: datetime

    class Config:
        from_attributes = True
