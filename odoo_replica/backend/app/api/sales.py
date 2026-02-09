from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.sale import SaleOrder, SaleOrderCreate
from app.crud import sale as crud_sale

router = APIRouter()

@router.post("/", response_model=SaleOrder)
def create_sale_order(order: SaleOrderCreate, db: Session = Depends(get_db)):
    return crud_sale.create_sale_order(db=db, order=order)

@router.get("/", response_model=List[SaleOrder])
def read_sale_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_sale.get_sale_orders(db, skip=skip, limit=limit)

@router.post("/{order_id}/confirm", response_model=SaleOrder)
def confirm_order(order_id: int, db: Session = Depends(get_db)):
    db_order = crud_sale.action_confirm(db, order_id=order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order
