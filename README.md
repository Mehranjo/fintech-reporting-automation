# Fintech Reporting Automation

![Sample metrics](preview.svg)

**Can a monthly payment report survive overlapping exports?**

A repeated Atlas row would inflate January volume by 1,200 cents. The importer skips identical duplicates and rejects conflicting IDs. Success rate uses unique attempts. Revenue here means gross paid volume before refunds or fees. Use one currency and one final status per ID. The script holds IDs in memory.

## Run locally

Synthetic fixtures only. No packages or credentials required. Use Python 3.10+.

~~~sh
python report.py sample.csv > monthly.csv
python -m unittest -v
~~~

## Sample output

~~~text
month,provider,attempts,paid,success_pct,paid_cents
2026-01,Atlas,2,1,50.00,1200
2026-02,Atlas,1,1,100.00,550
2026-02,Birch,2,2,100.00,1600
~~~

## Data flow

~~~mermaid
flowchart LR
    A[CSV export] --> B[Validate IDs] --> C[Monthly totals] --> D[CSV output]
~~~
