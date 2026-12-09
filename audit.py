import csv, json
from collections import Counter
from validator import validate

with open('transactions.csv', newline='') as f:
    seen = set()
    results = [dict(row, status=validate(row, seen)) for row in csv.DictReader(f)]
with open('audit_report.json', 'w') as f:
    json.dump({'summary': dict(Counter(r['status'] for r in results)), 'transactions': results}, f, indent=2)
print(json.dumps(dict(Counter(r['status'] for r in results)), indent=2))
