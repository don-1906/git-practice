#import Libraries

from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler,StringIndexer,OneHotEncoder
from pyspark.ml.regression import LinearRegression
from pyspark.ml import Pipeline

#Create Spark Session
spark = SparkSession.builder \
        .appName("Linear Regression") \
        .getOrCreate()  

#Load Data
df=spark.read.format("csv") \
        .option("header","true") \
        .option("inferSchema","true") \
        .load("test.csv")

#handle categorical data
#indexer = StringIndexer(inputCol="category", outputCol="categoryIndex")
#encoder = OneHotEncoder(inputCol="city_index", outputCol="city_vec")

#Feature Assembler -->combines colomns into a single vector column
assembler = VectorAssembler(
        inputCols=["X"],
        outputCol="features"

)

#model definition feature col is input data and label col is output data
#label col is output is target column and features col is assembler output column
lr = LinearRegression(
    featuresCol="features",
    labelCol="y"
)
#Create pipeline to provide automation instead of doing repeetion work
#pipeline = Pipeline(stages=[indexer, encoder, assembler, lr])
pipeline = Pipeline(stages=[assembler,lr])

#Split data into train and test
train,test = df.randomSplit([0.8,0.2])

#Train the model includes indexer hec assembler and linear regression
model = pipeline.fit(train)

#model tranform or predict
results = model.transform(test)

#show results
results.select("X","y","prediction").show()

#--------------------------------------------------------evaluate the model
# This means:

# You trained a Pipeline
# Pipeline has multiple stages like:
# VectorAssembler
# LinearRegression

# 👉 stages[-1] = last stage = LinearRegression model

lr_model = model.stages[-1]

print("Coefficients:", lr_model.coefficients)
print("Intercept:", lr_model.intercept)
print("R2:", lr_model.summary.r2)
print("RMSE:", lr_model.summary.rootMeanSquaredError)

#Stop Spark
spark.stop()