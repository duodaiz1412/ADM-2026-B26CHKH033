"""Lab 1: inspect the CSV with the shared local Spark configuration."""
from common import ROOT, spark_session
import csv

def main():
    spark = spark_session("Lab1-BikeSharing-Exploration")
    try:
        df = spark.read.csv(str(ROOT / "data/raw/hour.csv"), header=True, inferSchema=True)
        df.printSchema()
        df.show(10, truncate=False)
        print("Number of rows:", df.count())
        print("Number of columns:", len(df.columns))
        stats = df.select("temp", "hum", "windspeed", "cnt").describe()
        stats.show(truncate=False)
        out = ROOT / "reports/lab1/evidence/explore_stats.csv"
        out.parent.mkdir(parents=True, exist_ok=True)
        rows = stats.collect()
        with out.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(stats.columns)
            writer.writerows(rows)
        print(f"Saved: {out}")
    finally:
        spark.stop()

if __name__ == "__main__":
    main()
