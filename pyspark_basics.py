# ================================
# PySpark Complete Beginner Script
# ================================

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, avg, sum, count

def create_spark_session():
    """
    Create Spark Session
    """
    #SparkSession is the entry point of PySpark earlier it uses spark context sql context etc but not now
    spark = SparkSession.builder \
        .appName("PySpark Basic Example") \
        .master("local[*]") \
        .getOrCreate()
    #master helps in where it is running 1,2,* is for cpu cores
    #.getOrCreate for to check if spark session already exist or no spark session then it creates
    # .config("spark.executor.memory", "2g") \
    # .config("spark.driver.memory", "1g") \
    # .config("spark.sql.shuffle.partitions", "4") \  controll //elism 
    # use of \ line continujation or can use paraenthese ()
    print("✅ Spark Session Created")
    return spark


def create_dataframe(spark):
    """
    Create sample DataFrame
    """
    data = [
        (1, "Alice", 25, 50000),
        (2, "Bob", 30, 60000),
        (3, "Charlie", 35, 70000),
        (4, "David", 28, 45000),
        (5, "Eva", 40, 80000)
    ]

    columns = ["id", "name", "age", "salary"]

    df = spark.createDataFrame(data, columns)

    print("\n📌 Initial DataFrame:")
    df.show()

    return df


def transformations(df):
    """
    Apply Transformations
    """
    print("\n🔄 Applying Transformations...")

    # Select specific columns
    df_selected = df.select("name", "salary")
    print("\n➡️ Selected Columns:")
    df_selected.show()

    # Filter data
    df_filtered = df.filter(col("age") > 30)
    print("\n➡️ Filter Age > 30:")
    df_filtered.show()

    # Add new column
    df_new = df.withColumn(
        "salary_category",
        when(col("salary") > 60000, "High").otherwise("Low")
    )
    print("\n➡️ Added New Column (salary_category):")
    df_new.show()

    # Group By
    df_grouped = df_new.groupBy("salary_category").agg(
        avg("salary").alias("avg_salary"),
        count("*").alias("count")
    )
    print("\n➡️ Group By Salary Category:")
    df_grouped.show()

    return df_new


def actions(df):
    """
    Perform Actions
    """
    print("\n⚡ Performing Actions...")

    # Count rows
    total_rows = df.count()
    print(f"\n➡️ Total Rows: {total_rows}")

    # Collect data
    collected_data = df.collect()
    print("\n➡️ Collected Data:")
    for row in collected_data:
        print(row)

    # First row
    first_row = df.first()
    print("\n➡️ First Row:")
    print(first_row)

    # Take first 2 rows
    print("\n➡️ Take 2 Rows:")
    print(df.take(2))


def main():
    """
    Main Function
    """
    spark = create_spark_session()

    df = create_dataframe(spark)

    transformed_df = transformations(df)

    actions(transformed_df)

    # Stop Spark Session
    spark.stop()
    print("\n🛑 Spark Session Stopped")


# Entry Point
if __name__ == "__main__":
    main()