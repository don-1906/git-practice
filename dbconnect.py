from pyspark.sql import SparkSession

# ----------- CREATE SPARK SESSION -----------
spark = SparkSession.builder \
    .appName("OracleConnection") \
    .master("local[*]") \
    .config("spark.jars", "file:///C:/Users/LOQ/AppData/Local/Programs/Python/Python311/Lib/site-packages/pyspark/jars/ojdbc17.jar") \
    .config("spark.driver.extraJavaOptions", "-Djava.io.tmpdir=C:/temp") \
    .config("spark.executor.extraJavaOptions", "-Djava.io.tmpdir=C:/temp") \
    .getOrCreate()

# Reduce logs (clean output)
spark.sparkContext.setLogLevel("ERROR")

# ----------- READ FROM ORACLE -----------
try:
    df = spark.read.format("jdbc") \
        .option("url", "jdbc:oracle:thin:@//localhost:1521/oracledb") \
        .option("dbtable", "ECOM_DATA") \
        .option("user", "ashu") \
        .option("password", "ashu") \
        .option("driver", "oracle.jdbc.OracleDriver") \
        .load()

    print("✅ Data Loaded Successfully\n")
    df.show(20, False)

except Exception as e:
    print("❌ Error occurred:")
    print(e)

finally:
    # ----------- CLEAN EXIT -----------
    # spark.sparkContext.setLogLevel("ERROR")
    spark.stop()