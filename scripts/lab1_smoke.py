"""LAB 1: kiểm tra Spark local, DataFrame và tác vụ groupBy."""
import argparse
import json
import platform
from common import ROOT, spark_session, ensure_dirs
from pyspark.sql import functions as F

parser = argparse.ArgumentParser()
parser.add_argument('--groups', type=int, choices=[5, 10], default=5)
args = parser.parse_args()
group_count = args.groups
expected_group_size = 10000 // group_count
ensure_dirs()
spark = spark_session('ADM-Lab1-Smoke')
try:
    df = spark.range(0, 10000).withColumn('group_id', (F.col('id') % group_count))
    summary = [(int(r['group_id']), int(r['count'])) for r in df.groupBy('group_id').count().orderBy('group_id').collect()]
    result = {'spark_version': spark.version, 'python': platform.python_version(),
              'master': spark.sparkContext.master, 'rows': df.count(),
              'partitions': df.rdd.getNumPartitions(), 'groups': summary}
    name = 'lab1_environment.json' if group_count == 5 else 'lab1_environment_10.json'
    outfile = ROOT / 'reports' / name
    outfile.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(result, indent=2, ensure_ascii=False))
    assert result['rows'] == 10000 and len(result['groups']) == group_count
    assert all(c == expected_group_size for _, c in result['groups'])
finally:
    spark.stop()
