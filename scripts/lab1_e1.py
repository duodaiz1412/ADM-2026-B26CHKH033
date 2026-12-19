"""E1: compare only compute time, not Spark initialization."""
import argparse
import csv
import platform
from pathlib import Path
from statistics import median
from time import perf_counter
from pyspark.sql import SparkSession, functions as F

def run(master):
    spark = (SparkSession.builder.appName("ADM-Lab1-E1").master(master)
             .config("spark.sql.shuffle.partitions", 4)
             .config("spark.default.parallelism", 4)
             .config("spark.sql.adaptive.enabled", "false")
             .config("spark.driver.memory", "2g").getOrCreate())
    try:
        if spark.sparkContext.master != master:
            raise RuntimeError("Unexpected Spark master")
        data = spark.range(0, 2_000_000, numPartitions=4)
        workload = (data.withColumn("bucket", F.col("id") % 100)
                    .groupBy("bucket").agg(F.sum("id").alias("id_total")).orderBy("bucket"))
        partitions = data.rdd.getNumPartitions()
        warmup = workload.collect()
        times = []
        for _ in range(3):
            start = perf_counter()
            output = workload.collect()
            times.append(perf_counter() - start)
            assert output == warmup
        return [master, partitions, *times, median(times), platform.platform()]
    finally:
        spark.stop()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("master", choices=["local[1]", "local[2]"])
    args = parser.parse_args()
    row = run(args.master)
    out = Path(__file__).resolve().parents[1] / "reports/lab1/evidence" / f"e1_local{args.master[6]}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["master", "input_partitions", "run1_s", "run2_s", "run3_s", "median_s", "os"])
        writer.writerow(row)
    print(row)
