"""Independent CSV verification. This is NOT a Spark run."""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
COLS = ("temp", "hum", "windspeed", "cnt")

def reference(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        columns = reader.fieldnames
    stats = {}
    for col in COLS:
        values = [float(r[col]) for r in rows]
        stats[col] = dict(count=len(values), mean=mean(values), stddev=stdev(values),
                          min=min(values), max=max(values))
    groups = defaultdict(list)
    for row in rows:
        if int(row["workingday"]) == 1:
            groups[int(row["hr"])].append(int(row["cnt"]))
    by_hour = [dict(hr=h, total=sum(v), count=len(v), avg_cnt=mean(v))
               for h, v in sorted(groups.items())]
    return dict(method="Independent Python CSV; not Spark evidence",
                rows=len(rows), columns=columns, first_ten=rows[:10], stats=stats,
                target_identity_all=all(int(r["cnt"]) == int(r["casual"]) + int(r["registered"]) for r in rows),
                workingday_by_hour=by_hour)

if __name__ == "__main__":
    result = reference(ROOT / "data/raw/hour.csv")
    assert result["rows"] == 17544 and len(result["columns"]) == 17
    assert result["target_identity_all"]
    out = ROOT / "reports/lab1/evidence/reference_python.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("Python reference:", result["rows"], "rows,", len(result["columns"]), "columns")
    for hour in (8, 18):
        print(next(r for r in result["workingday_by_hour"] if r["hr"] == hour))
