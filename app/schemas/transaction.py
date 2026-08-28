from pydantic import BaseModel
from datetime import datetime
from utils.enums import TransactionType

class TransactionCreate(BaseModel):
    amount: float
    type: TransactionType
    category: str
    account_id: str
    description: str | None = None
    date: datetime = datetime.utcnow()
