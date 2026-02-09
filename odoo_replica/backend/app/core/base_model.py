from sqlalchemy import Column, Integer, DateTime
from sqlalchemy.orm import declarative_base, declared_attr
from datetime import datetime

Base = declarative_base()

class OdooBase:
    id = Column(Integer, primary_key=True, index=True)
    
    # Odoo-like magic columns
    create_date = Column(DateTime, default=datetime.utcnow)
    write_date = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    @declared_attr
    def __tablename__(cls) -> str:
        import re
        name = cls.__name__
        return re.sub(r'(?<!^)(?=[A-Z])', '_', name).lower()

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
