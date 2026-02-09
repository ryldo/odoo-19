from sqlalchemy.orm import Session
from app.models.partner import ResPartner
from app.schemas.partner import ContactCreate, ContactUpdate

def get_partner(db: Session, partner_id: int):
    return db.query(ResPartner).filter(ResPartner.id == partner_id).first()

def get_partners(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ResPartner).offset(skip).limit(limit).all()

def create_partner(db: Session, partner: ContactCreate):
    db_partner = ResPartner(**partner.dict())
    
    # Odoo Logic: Compute complete_name
    if db_partner.parent_id:
        parent = get_partner(db, db_partner.parent_id)
        if parent:
            db_partner.complete_name = f"{parent.name}, {db_partner.name}"
        else:
            db_partner.complete_name = db_partner.name
    else:
        db_partner.complete_name = db_partner.name
        
    db.add(db_partner)
    db.commit()
    db.refresh(db_partner)
    return db_partner

def update_partner(db: Session, partner_id: int, partner: ContactUpdate):
    db_partner = get_partner(db, partner_id)
    if not db_partner:
        return None
    
    update_data = partner.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_partner, key, value)
    
    # Re-compute complete_name if needed
    if "name" in update_data or "parent_id" in update_data:
        if db_partner.parent_id:
            parent = get_partner(db, db_partner.parent_id)
            db_partner.complete_name = f"{parent.name}, {db_partner.name}" if parent else db_partner.name
        else:
            db_partner.complete_name = db_partner.name
            
    db.commit()
    db.refresh(db_partner)
    return db_partner
