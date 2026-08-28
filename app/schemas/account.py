from pydantic import BaseModel
from utils.enums import AccountType


class AccountCreate(BaseModel):
    name: str
    type: AccountType
    balance: float = 0.0

class AccountResponse(AccountCreate):
    id: str
