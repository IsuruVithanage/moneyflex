from fastapi import APIRouter, Depends

from app.core.database import get_db
from app.schemas.account import AccountCreate
from app.models.account import AccountModel
from app.repositories.account_repo import AccountRepository

router = APIRouter(prefix="/accounts", tags=["Accounts"])


@router.post("/")
async def create_account(account: AccountCreate, db=Depends(get_db)):
    repo = AccountRepository(db)
    model = AccountModel(**account.model_dump())
    account_id = await repo.create(model)
    return {"id": account_id}
