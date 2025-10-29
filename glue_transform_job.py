# Glue PySpark job that reads raw XML files from S3, extracts timestamps and titles, and writes a CSV summary.
from pyspark.sql import SparkSession
from pyspark.sql.functions import input_file_name, udf
from pyspark.sql.types import StringType, TimestampType
import xml.etree.ElementTree as ET

spark = SparkSession.builder.appName('aws_fault_transform').getOrCreate()

# Replace with your bucket path
raw_path = "s3://datasphere-aws-fault-logs/raw/"
out_path = "s3://datasphere-aws-fault-summary/"

# Read XML files as text
df = spark.read.text(raw_path)

def parse_rss(text):
    try:
        root = ET.fromstring(text)
        items = root.findall('.//item')
        entries = []
        for it in items:
            title = it.find('title').text if it.find('title') is not None else ''
            pubDate = it.find('pubDate').text if it.find('pubDate') is not None else ''
            entries.append((title, pubDate))
        # return a single string with JSON-like lines
        return '\n'.join([f'{t}|||{p}' for t,p in entries])
    except Exception as e:
        return ''

parse_udf = udf(parse_rss, StringType())
parsed = df.withColumn('parsed', parse_udf(df.value))

# Explode parsed lines and split; simple approach for demo purposes
lines = parsed.selectExpr("explode(split(parsed, '\\n')) as line").filter("length(line) > 0")
split_df = lines.selectExpr("split(line, '\\\|\\|\\|') as parts").selectExpr("parts[0] as title", "parts[1] as pubDate")

# Write CSV summary
split_df.write.mode('overwrite').csv(out_path)
spark.stop()