"""Reconcile example event costs by category. No individual vendor IDs are present."""
from decimal import Decimal
from pathlib import Path
from collections import defaultdict
import csv

root = Path(__file__).parent / 'results'
groups = defaultdict(list)
with (root/'spending.csv').open() as f:
    for r in csv.DictReader(f):
        if r['travel']=='0' and r['id'].startswith('E'):
            groups[r['item']].append(r)
with (root/'supplier_review.csv').open('w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['category','events','approved_eur','paid_eur','variance_eur','gross_above_approval_eur','largest_positive_gap_event','largest_positive_gap_eur'])
    for item, rows in sorted(groups.items()):
        approved = sum(Decimal(r['approved']) for r in rows)
        paid = sum(Decimal(r['paid']) for r in rows)
        gaps = [(Decimal(r['paid'])-Decimal(r['approved']),r['id']) for r in rows]
        largest, event = max(gaps)
        w.writerow([item,len(set(r['id'] for r in rows)),approved,paid,paid-approved,
                    sum(max(0,g) for g,_ in gaps),event if largest>0 else '',max(0,largest)])
