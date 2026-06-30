from pyspark.sql import SparkSession
from pyspark.sql.functions import explode,split

spark = SparkSession.builder \
        .appName("word count") \
        .getOrCreate()
#using RDD 
# sc=spark.sparkContext
# rdd = sc.textFile("data.txt")

# word_counts = (
#     rdd.flatMap(lambda line: line.split("2"))   # split words and flat map flattens data
#        .map(lambda word: (word, 1))             # (word,1)
#        .reduceByKey(lambda a, b: a + b)         # sum
# )
# word_counts.collect()
# print(word_counts.collect())

#using DF

df=spark.read.text("data.txt")

word_count = (
    df.select(explode(split(df.value," ")).alias("word"))#(Split) sentence into words and explode() Converts array → multiple rows
    .groupBy("word") 
    .count() #both group by and count used for aggreagation 

)
word_count.show()

#topics learned

# 1. Lazy Evaluation

# Nothing runs until:

# .show() / .collect()
# 🔥 2. DAG (Directed Acyclic Graph)

# Spark builds execution plan:

# textFile → flatMap → map → reduceByKey
# 🔥 3. Transformations vs Actions
# Type	Example
# Transformation	map, flatMap
# Action	collect, show
# 🔥 4. Shuffle Concept

# 👉 Happens in:

# reduceByKey()
# groupBy()

# ⚠️ Expensive step

# 🔥 5. Parallel Execution

# Each partition processed independently