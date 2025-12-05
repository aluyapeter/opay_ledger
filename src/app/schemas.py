from pydantic import BaseModel, EmailStr, Field
from decimal import Decimal
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserResponse(UserBase):
    id: int
    balance: Decimal
    created_at: datetime

    class Config:
        from_attributes = True

class DepositCreate(BaseModel):
    amount: Decimal = Field(..., gt=0, decimal_places=2)

class TransferCreate(BaseModel):
    receiver_email: EmailStr
    amount: Decimal = Field(..., gt=0, decimal_places=2)

class TransactionResponse(BaseModel):
    id: int
    sender_email: Optional[str] = None
    receiver_email: Optional[str] = None
    amount: Decimal
    status: str
    timestamp: datetime

    class Config:
        from_attributes = True