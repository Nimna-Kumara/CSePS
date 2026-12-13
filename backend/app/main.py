from fastapi import FastAPI

from app.core.database import engine, Base
from app.models.user import User

from app.api.v1.router import api_router

app = FastAPI(
    title="CSePS API",
    description="Cryptographically Secure E-Procurement System",
    version="1.0.0"
    )

# Create database tables
Base.metadata.create_all(bind=engine)



app.include_router(
    api_router,
    prefix="/api/v1"
)


@app.get("/")
def root():
    return {"message": "CSePS API is running"}