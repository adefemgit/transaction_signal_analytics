
import datetime as dt



from dataclasses import dataclass

@dataclass
class Transaction:
    amount: float
    date: dt.date
    category: str
    merchant: str | None = None
    note: str | None = None