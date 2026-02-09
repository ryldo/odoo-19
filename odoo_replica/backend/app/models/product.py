from sqlalchemy import Column, String, Integer, Boolean, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.core.base_model import Base, OdooBase

class ProductTemplate(Base, OdooBase):
    name = Column(String(255), nullable=False)
    description = Column(String)
    type = Column(String(50), default="consu") # consu, service, product
    list_price = Column(Numeric(19, 4), default=0.0)
    standard_price = Column(Numeric(19, 4), default=0.0)
    active = Column(Boolean, default=True)
    
    products = relationship("ProductProduct", back_populates="product_tmpl")

class ProductProduct(Base, OdooBase):
    product_tmpl_id = Column(Integer, ForeignKey("product_template.id"))
    barcode = Column(String(255))
    default_code = Column(String(255)) # Internal Reference
    
    product_tmpl = relationship("ProductTemplate", back_populates="products")
