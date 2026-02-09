from fastapi import FastAPI
from app.api import contacts, sales, core_modules
from app.core.base_model import Base

app = FastAPI(title="Odoo Replica API", version="1.0.0")

# Register Routers
app.include_router(contacts.router, prefix="/api/contacts", tags=["Contacts"])
app.include_router(sales.router, prefix="/api/sales", tags=["Sales"])
app.include_router(core_modules.router, prefix="/api/core", tags=["Core Modules"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Odoo Replica API"}
