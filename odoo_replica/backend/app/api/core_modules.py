from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.core_modules import Lead, LeadCreate, PurchaseOrder, PurchaseOrderCreate, StockPicking
from app.crud import core_modules as crud_core

router = APIRouter()

# CRM
@router.post("/leads", response_model=Lead)
def create_lead(lead: LeadCreate, db: Session = Depends(get_db)):
    return crud_core.create_lead(db, lead)

@router.get("/leads", response_model=List[Lead])
def read_leads(db: Session = Depends(get_db)):
    return crud_core.get_leads(db)

# Purchases
@router.post("/purchases", response_model=PurchaseOrder)
def create_purchase(order: PurchaseOrderCreate, db: Session = Depends(get_db)):
    return crud_core.create_purchase_order(db, order)

@router.get("/purchases", response_model=List[PurchaseOrder])
def read_purchases(db: Session = Depends(get_db)):
    return crud_core.get_purchase_orders(db)

# Stock (Simplified)
@router.get("/stock", response_model=List[StockPicking])
def read_stock(db: Session = Depends(get_db)):
    return db.query(crud_core.StockPicking).all()
