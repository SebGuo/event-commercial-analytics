# Supplier renewal checklist

[Cost reconciliation](results/supplier_review.csv) · [Source ledger](results/spending.csv) · [Event review](README.md)

## What the public ledger supports

Run `python supplier_review.py` from the repository root. The script groups E1–E8 by expense category, excludes staff travel and the separate meetup pilot, and compares paid and approved EUR. Gross excess sums only positive line differences. Net variance also counts payments below approval.

Venue payments exceeded approvals by €177.80 on positive lines and €155.78 overall. Start with E8 (€60.04). For catering, E4 alone accounts for €92.37 of the €158.97 gross excess. Check the original currency, settlement rate, quantities and signed scope changes before challenging an invoice.

## What to collect before renewal

The generated ledger has no supplier IDs, delivery timestamps or acceptance records. These measures are proposed controls. No ratings are assigned to individual suppliers.

| Check | Evidence and definition | Decision |
|---|---|---|
| Price | Compare invoice and signed quote in the same currency after approved scope changes. Record settlement costs separately. | Reconcile unsupported charges before renewal. |
| Reliability | Divide milestones accepted on time by milestones due. Record missed critical deadlines separately. | Require a recovery plan for any missed critical deadline. |
| Quality | Divide deliverables requiring supplier rework by deliverables reviewed. Keep sign-off notes. | Agree acceptance tests and owners for repeated defects. |
| Value | Compare equivalent bids including cancellation terms and replacement costs. | Renew if delivery evidence and price support it. Seek competing bids if material issues remain unresolved. |

Keep missing measures unscored. Review event funding separately from supplier performance. A well-delivered event can still fail to cover costs. The professional negotiation result of 15% and the playbook cost reduction of 20% use different baselines and cannot be inferred from these example payments.
