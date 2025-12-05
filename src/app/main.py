from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from . import models, schemas, crud, database


app = FastAPI(title="Opay Ledger System")

async def get_db_session():
    async with database.AsyncSessionLocal() as session:
        yield session

@app.get("/")
async def health_check():
    return {
        "status": "active",
        "system": "Opay Ledger",
        "version": "1.0.0"
    }

@app.post("/users/", response_model=schemas.UserResponse, status_code=201)
async def register_user(user: schemas.UserCreate, db: AsyncSession = Depends(get_db_session)):
    db_user = await crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already belongs to another account holder")
    
    return await crud.create_user(db=db, user=user)