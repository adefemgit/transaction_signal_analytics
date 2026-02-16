from collections import defaultdict
from typing import Iterable

from model import Transaction


def month_str(t: Transaction) -> str:
    return f"{t.date.year:04d} - {t.date.month:02d}"



def monthly_totals(transactions: Iterable[Transaction]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)

    for t in transactions:

        if t.amount > 0:
            raise ValueError (f"Transactions must be greater than 0")

        if not t.category:
            raise ValueError (f"Transaction must have a category")


        totals[month_str(t)] += t.amount

    return dict (totals)

def avg_monthly_spending(totals: dict[str, float]) -> float:

    if not totals:
        return 0



    avg =  sum(totals.values())/len(totals)
    return avg


def category_totals(transactions) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)

    for t in transactions:
        if not t.category:
            raise ValueError (f"Transactions category cannot be empty")

        totals[t.category] += t.amount
    return dict (totals)

















