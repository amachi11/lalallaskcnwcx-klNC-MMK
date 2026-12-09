from decimal import Decimal

LIMIT = Decimal('10000')

def validate(row, seen):
    if row['id'] in seen:
        return 'duplicate'
    amount = Decimal(row['amount'])
    if amount < 0:
        return 'invalid_amount'
    if amount > LIMIT:
        return 'limit_exceeded'
    if row['currency'] not in {'CAD', 'USD'}:
        return 'invalid_currency'
    seen.add(row['id'])
    return 'accepted'
