from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class ContactBase(BaseModel):
    name: str
    is_company: bool = False
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    street: Optional[str] = None
    city: Optional[str] = None
    zip: Optional[str] = None
    vat: Optional[str] = None
    active: bool = True

class ContactCreate(ContactBase):
    parent_id: Optional[int] = None

class ContactUpdate(ContactBase):
    name: Optional[str] = None

class Contact(ContactBase):
    id: int
    complete_name: Optional[str] = None
    parent_id: Optional[int] = None
    create_date: datetime
    write_date: datetime

    class Config:
        from_attributes = True
