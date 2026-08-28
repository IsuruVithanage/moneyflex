from fastapi import APIRouter, Depends

from app.core.database import get_db
from app.schemas.transaction import TransactionCreate
from app.models.transaction import TransactionModel
from app.repositories.transaction_repo import TransactionRepository

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("/")
async def create_transaction(tx: TransactionCreate, db=Depends(get_db)):
    repo = TransactionRepository(db)
    model = TransactionModel(**tx.model_dump())
    await repo.create(model)
    return {"status": "success"}
