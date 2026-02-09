from sqlalchemy import Column, String, Integer, Numeric, ForeignKey, Date, Boolean
from sqlalchemy.orm import relationship
from app.core.base_model import Base, OdooBase

class AccountJournal(Base, OdooBase):
    name = Column(String(255))
    code = Column(String(10))
    type = Column(String(20)) # sale, purchase, cash, bank

class AccountMove(Base, OdooBase):
    name = Column(String(50), unique=True)
    move_type = Column(String(20)) # out_invoice, in_invoice, entry
    state = Column(String(20), default="draft")
    date = Column(Date)
    partner_id = Column(Integer, ForeignKey("res_partner.id"))
    journal_id = Column(Integer, ForeignKey("account_journal.id"))
    amount_total = Column(Numeric(19, 4), default=0.0)
    payment_state = Column(String(20), default="not_paid")
    
    # Peru Specific
    l10n_latam_document_type_id = Column(String(2)) # SUNAT Catalog 01: 01=Factura, 03=Boleta
    l10n_pe_edi_operation_type = Column(String(2), default="01") # Catalog 51: 01=Venta Interna
    
    lines = relationship("AccountMoveLine", back_populates="move", cascade="all, delete-orphan")

class AccountMoveLine(Base, OdooBase):
    move_id = Column(Integer, ForeignKey("account_move.id"), nullable=False)
    name = Column(String(255))
    account_id = Column(Integer)
    debit = Column(Numeric(19, 4), default=0.0)
    credit = Column(Numeric(19, 4), default=0.0)
    product_id = Column(Integer, ForeignKey("product_product.id"))
    
    move = relationship("AccountMove", back_populates="lines")
