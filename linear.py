from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression

# Create Spark Session
spark = SparkSession.builder \
    .appName("Linear Regression") \
    .master("local[*]") \
    .getOrCreate()

# Read CSV
df = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .option("delimiter", ",") \
    .load("yahoo_finance.csv")

# Show Data
#df.show(5)
df.select("ticker", "currentPrice", "volume").show()
# Print Schema (VERY IMPORTANT)
#df.printSchema()

assembler = VectorAssembler(
        inputCols=["currentPrice","volume"],
        outputCol="features"

)
df = assembler.transform(df)
df.show(5)


# Stop Spark
spark.stop()