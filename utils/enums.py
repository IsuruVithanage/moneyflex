from enum import Enum

class AccountType(str, Enum):
    CASH = "CASH"
    BANK = "BANK"

class TransactionType(str, Enum):
    EXPENSE = "EXPENSE"
    INCOME = "INCOME"
    LEND = "LEND"
    GIFT_GIVEN = "GIFT_GIVEN"
    GIFT_RECEIVED = "GIFT_RECEIVED"
