from fastapi import FastAPI
from app.routes import account, transaction

app = FastAPI(title="Cash Flow Tracker")

app.include_router(account.router)
app.include_router(transaction.router)
