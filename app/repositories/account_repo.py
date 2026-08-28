from app.models.account import AccountModel


class AccountRepository:
    def __init__(self, db):
        self.collection = db["accounts"]

    async def create(self, account: AccountModel):
        data = account.model_dump(by_alias=True, exclude={"id"})
        result = await self.collection.insert_one(data)
        return str(result.inserted_id)

    async def get_all(self):
        accounts = []
        async for doc in self.collection.find():
            accounts.append(AccountModel(**doc).model_dump())
        return accounts
