import random
import datetime
from .db import engine, Base, SessionLocal
from .models import Transaction

Base.metadata.create_all(bind=engine)

CATEGORIES = ["food", "travel", "shopping", "utilities", "entertainment", "health", "education", "other"]
MERCHANTS = ["Amazon", "Flipkart", "Swiggy", "Zomato", "Uber", "BigBazaar", "Reliance", "Starbucks"]

SAMPLE_USERS = [1, 2, 3]


def seed_transactions(n=100):
    session = SessionLocal()
    for _ in range(n):
        user_id = random.choice(SAMPLE_USERS)
        amount = round(random.uniform(100, 5000), 2)
        category = random.choice(CATEGORIES)
        merchant = random.choice(MERCHANTS)
        days_ago = random.randint(0, 90)
        transaction_date = datetime.datetime.now() - datetime.timedelta(days=days_ago)
        txn = Transaction(
            user_id=user_id,
            amount=amount,
            category=category,
            merchant=merchant,
            transaction_date=transaction_date
        )
        session.add(txn)
    session.commit()
    session.close()

if __name__ == "__main__":
    seed_transactions(200)
    print("Seeded 200 transactions.")
