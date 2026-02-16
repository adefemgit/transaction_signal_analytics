from collections import defaultdict
from typing import Iterable

from model import Transaction


def month_str(t: Transaction) -> str:
    return f"{t.date.year:04d}-{t.date.month:02d}"



def monthly_totals(transactions: Iterable[Transaction]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)

    for t in transactions:

        if t.amount <= 0:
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


def spending_hike(monthly: dict[str, float], threshold: float = 0.40) -> list[dict]:


   if len(monthly) < 2:
       return []

   months = sorted(monthly.keys())
   hikes: list[dict] = []

   for i in range (1, len(months)):
       prev = months[i - 1]
       curr = months[i]

       prev_total = monthly[prev]
       curr_total = monthly[curr]

       if prev_total == 0:
           if curr_total > 0:
               hikes.append({
                   "month": curr,
                   "previous_month": prev,
                   "previous_total": prev_total,
                   "current_total": curr_total,
                   "percent_change": None
               })
           continue

       if curr_total >= prev_total * (1 + threshold):
            percent_change = (curr_total - prev_total) / prev_total

            hikes.append({
                "month": curr,
                "previous_month": prev,
                "previous_total": prev_total,
                "current_total": curr_total,
                "percent_change": percent_change
            })


   return hikes


monthly = {"2026-01": 100, "2026-02": 120, "2026-03": 180}
print(spending_hike(monthly, threshold=0.40))


















