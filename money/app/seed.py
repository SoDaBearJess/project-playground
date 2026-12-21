"""Fake sample data so you have something to look at. Replace with real imports later."""
import random
from datetime import date, timedelta
from .models import Account, Budget, Category, Transaction

SPENDING = {
    "Groceries":  (["Costco", "Trader Joe's", "Safeway"], 2500, 16000, 7),
    "Dining":     (["Chipotle", "Blue Bottle Coffee", "Thai Palace"], 800, 6500, 9),
    "Transport":  (["Shell Gas", "Uber"], 1500, 5500, 4),
    "Shopping":   (["Amazon", "Target"], 1500, 12000, 4),
    "Subscriptions": (["Netflix", "Spotify", "Gym Membership"], 1099, 4500, 3),
    "Utilities":  (["City Water", "Power Co"], 6000, 14000, 2),
}
BUDGETS = {"Groceries": 45000, "Dining": 20000, "Transport": 15000,
           "Shopping": 15000, "Subscriptions": 8000, "Utilities": 20000}


def seed_if_empty(db):
    if db.query(Transaction).first():
        return
    random.seed(42)
    acct = Account(name="Sample Checking", type="checking")
    cats = {n: Category(name=n) for n in [*SPENDING, "Income"]}
    db.add_all([acct, *cats.values()])
    db.flush()
    db.add_all(Budget(category_id=cats[n].id, amount_cents=c) for n, c in BUDGETS.items())

    today = date.today()
    for offset in range(90, -1, -1):
        d = today - timedelta(days=offset)
        if d.day == 1:
            db.add(Transaction(account_id=acct.id, date=d, amount_cents=420000,
                               description="Paycheck", category_id=cats["Income"].id))
        for name, (merchants, lo, hi, per_month) in SPENDING.items():
            if random.random() < per_month / 30:
                db.add(Transaction(
                    account_id=acct.id, date=d,
                    amount_cents=-random.randint(lo, hi),
                    description=random.choice(merchants),
                    # leave ~15% uncategorized so you can practice the dropdown
                    category_id=None if random.random() < 0.15 else cats[name].id,
                ))
    db.commit()
