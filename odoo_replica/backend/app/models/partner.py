from sqlalchemy import Column, String, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.core.base_model import Base, OdooBase

class ResPartner(Base, OdooBase):
    name = Column(String(255), nullable=False)
    complete_name = Column(String(512))
    is_company = Column(Boolean, default=False)
    email = Column(String(255))
    phone = Column(String(50))
    street = Column(String(255))
    city = Column(String(100))
    zip = Column(String(20))
    vat = Column(String(50)) # RUC or DNI
    l10n_latam_identification_type_id = Column(String(2)) # SUNAT Catalog 06: 6=RUC, 1=DNI
    l10n_pe_district = Column(String(100))
    active = Column(Boolean, default=True)
    
    # Hierarchy
    parent_id = Column(Integer, ForeignKey("res_partner.id"))
    parent = relationship("ResPartner", remote_side="ResPartner.id", backref="child_ids")
