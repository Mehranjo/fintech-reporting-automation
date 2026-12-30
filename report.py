import csv
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path


def aggregate(rows):
    seen = {}
    groups = defaultdict(lambda: [0, 0, 0])
    for key, day, bank, status, amount in rows:
        month = date.fromisoformat(day).strftime("%Y-%m")
        if not key or not bank or status not in {"paid", "failed"} or int(amount) < 0:
            raise ValueError("Invalid payment record")
        record = day, bank, status, int(amount)
        if key in seen:
            if seen[key] != record:
                raise ValueError("Conflicting payment ID")
            continue
        seen[key] = record
        group = groups[month, bank]
        group[0] += 1
        if status == "paid":
            group[1] += 1
            group[2] += int(amount)
    return [(m, b, n, p, f"{100*p/n:.2f}", v)
            for (m, b), (n, p, v) in sorted(groups.items())]


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sample.csv")
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        if next(reader, []) != ["id", "date", "provider", "status", "cents"]:
            raise ValueError("Unexpected columns")
        result = aggregate(reader)
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["month", "provider", "attempts", "paid", "success_pct", "paid_cents"])
    out.writerows(result)
