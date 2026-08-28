from app.models.transaction import TransactionModel


class TransactionRepository:
    def __init__(self, db):
        self.collection = db["transactions"]

    async def create(self, tx: TransactionModel):
        data = tx.model_dump(by_alias=True, exclude={"id"})
        await self.collection.insert_one(data)
