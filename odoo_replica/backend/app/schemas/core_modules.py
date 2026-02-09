from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from decimal import Decimal

# CRM
class LeadBase(BaseModel):
    name: str
    partner_id: Optional[int] = None
    type: str = "lead"
    expected_revenue: Decimal = 0.0
    probability: Decimal = 0.0

class LeadCreate(LeadBase):
    pass

class Lead(LeadBase):
    id: int
    stage_id: Optional[int] = None
    create_date: datetime

    class Config:
        from_attributes = True

# Purchases
class PurchaseOrderLineBase(BaseModel):
    product_id: int
    product_qty: Decimal
    price_unit: Decimal

class PurchaseOrderLine(PurchaseOrderLineBase):
    id: int
    price_subtotal: Decimal

    class Config:
        from_attributes = True

class PurchaseOrderBase(BaseModel):
    partner_id: int
    state: str = "draft"

class PurchaseOrderCreate(PurchaseOrderBase):
    lines: List[PurchaseOrderLineBase]

class PurchaseOrder(PurchaseOrderBase):
    id: int
    name: str
    amount_total: Decimal
    lines: List[PurchaseOrderLine]

    class Config:
        from_attributes = True

# Stock
class StockMoveBase(BaseModel):
    product_id: int
    product_uom_qty: Decimal

class StockMove(StockMoveBase):
    id: int
    state: str

    class Config:
        from_attributes = True

class StockPickingBase(BaseModel):
    partner_id: Optional[int] = None
    picking_type: str
    origin: Optional[str] = None

class StockPicking(StockPickingBase):
    id: int
    name: str
    state: str
    moves: List[StockMove]

    class Config:
        from_attributes = True
