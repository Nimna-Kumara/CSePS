from fastapi import FastAPI

from app.core.database import engine, Base
from app.models.user import User

app = FastAPI(title="CSePS API")

# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "CSePS API is running"}