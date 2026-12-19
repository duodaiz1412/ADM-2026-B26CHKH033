"""E2: Spark aggregation and independent checks at 08:00 and 18:00."""
import csv
from math import isclose
from common import ROOT, spark_session
from lab1_reference import reference
from pyspark.sql import functions as F

def main():
    input_csv = ROOT / "data/raw/hour.csv"
    expected = {v["hr"]: v for v in reference(input_csv)["workingday_by_hour"]}
    spark = spark_session("ADM-Lab1-E2")
    try:
        df = spark.read.csv(str(input_csv), header=True, inferSchema=True)
        result = (df.filter(F.col("workingday") == 1)
                  .groupBy("hr").agg(F.count("cnt").alias("count"),
                                     F.sum("cnt").alias("total"),
                                     F.avg("cnt").alias("avg_cnt"))
                  .orderBy("hr"))
        result.show(24, truncate=False)
        rows = {row.hr: row.asDict() for row in result.collect()}
        for hour in (8, 18):
            actual, check = rows[hour], expected[hour]
            assert actual["count"] == check["count"] and actual["total"] == check["total"]
            assert isclose(actual["avg_cnt"], check["avg_cnt"], rel_tol=1e-12)
            print(f"PASS {hour:02}:00: {actual['total']}/{actual['count']} = {actual['avg_cnt']:.6f}")
        out = ROOT / "reports/lab1/evidence/e2_spark.csv"
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["hr", "count", "total", "avg_cnt"])
            writer.writeheader()
            writer.writerows(rows.values())
    finally:
        spark.stop()

if __name__ == "__main__":
    main()
