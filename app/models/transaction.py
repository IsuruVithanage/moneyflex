from datetime import datetime
from typing import Optional
from bson import ObjectId
from pydantic import BaseModel, Field

from utils.enums import TransactionType


class TransactionModel(BaseModel):
    id: Optional[str] = Field(alias="_id")
    amount: float
    type: TransactionType
    category: str
    account_id: str
    description: Optional[str] = None
    date: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        json_encoders = {
            ObjectId: str
        }
