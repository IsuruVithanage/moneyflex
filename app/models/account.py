from datetime import datetime
from typing import Optional
from bson import ObjectId
from pydantic import BaseModel, Field

from utils.enums import AccountType


class AccountModel(BaseModel):
    id: Optional[str] = Field(alias="_id")
    name: str
    type: AccountType
    balance: float = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        json_encoders = {
            ObjectId: str
        }
