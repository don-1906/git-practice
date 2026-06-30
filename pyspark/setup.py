

from pyspark.sql import SparkSession
from pyspark.sql.functions import col,broadcast, isnull,count,when

def create_spark_session():
    """
    Create Spark Session
    """
    spark = SparkSession.builder \
        .appName("practiceSpark") \
        .master("local[*]") \
        .getOrCreate()
    
    print("✅ Spark Session Created")
    return spark

# def createDataframe(spark):
#     data = [
#         (1, "Alice", 25, 50000),
#         (2, "Bob", 30, 60000),
#         (3, "Charlie", 35, 70000),
#         (4, "David", 28, 45000),
#         (5, "Eva", 40, 80000)
#     ]

#     columns = ["id", "name", "age", "salary"]

#     df = spark.createDataFrame(data, columns)

#     print("\n📌 Initial DataFrame:")
#     df.show()

#     return df

def reading_csv(spark):
    df = spark.read.csv("practice.csv", header=True, inferSchema=True)
    #inferschema scans the data and automatically assigns the data type to each column it can be slow because scans the entire data to determine the schema but it is very useful when you have large datasets and you want to avoid manually specifying the schema
    #header=True means first row is header and it will be used as column names
    #delimiter=',' is default so no need to mention it used for comma tab serpated files
    
    return df

#def operation_csv(df):
    # df.show(5,truncate=False)
    # df.printSchema()
    # df.select("first_name","age").show()
    # df.filter(df["salary"]>30).show()
    # print(df.count())
    # print(df.summary().show())
    #df.select("first_name","age").where(col("salary")>20000).show()
    #df.withColumn("age_plus_10", col("age") + 10).show()

# def join_operation(df1,df2):
#     normal_join=df1.join(df2,df1["id"]==df2["id"],"inner") #normal join
#     broadcast_join=df1.join(broadcast(df2),df1["id"]==df2["id"],"inner") #broadcast join for small datasets
#     print("===== Normal Join Plan =====")
#     normal_join.explain(True)

#     print("===== Broadcast Join Plan =====")
#     broadcast_join.explain(True)

    # print("===== Broadcast Join Output =====")
    # broadcast_join.show()

def handling_nulls(df):
    null_counts=df.select([count(when(isnull(c),c)).alias(c) for c in df.columns])
    print("Null Value Counts:")
    null_counts.show()

def main():
    spark=create_spark_session()
    # df=createDataframe(spark)
    df=reading_csv(spark)
    handling_nulls(df)
    # operation_csv(df)
    #df1=spark.createDataFrame([(1,"Alice",25),(2,"Bob",30),(3,"Charlie",35)],["id","name","age"])
    #df2=spark.createDataFrame([(2,"New York"),(2,"Los Angeles"),(3,"Chicago")],["id","city"])
    #join_operation(df1,df2)

    

if __name__ == "__main__":
    main()