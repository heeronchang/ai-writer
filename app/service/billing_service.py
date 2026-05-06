from app.core.config import settings
from app.models.usage import UsageRecord


def calculate_cost(tokens: int = 0):
    return int(tokens) / 1000 * settings.PRICE_PER_1K


def deduct_balance(user, cost, db):
    if user.balance < cost:
        raise Exception("Insufficient balance")
    user.balance -= cost
    db.commit()


def save_usage(user_id, tokens, cost, db):
    record = UsageRecord(user_id=user_id, total_tokens=tokens, cost=cost)
    db.add(record)
    db.commit()
