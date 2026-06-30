from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, avg, sum, count
def newSession():
    spark = SparkSession.builder \
            .appName("myfirstapp") \
            .master("local[2]")\
            .getOrCreate()
    print("Successfully created")
    return spark



def databoii(spark):

    data = [
    (1, "ashutosh","satna"),
    (2,"raj","katni"),
    (3,"Rishika", "Betul")
    ]
    coloumns=["No" , "Name" ,"City"]

    df= spark.createDataFrame(data,coloumns)
    print("Data frame created ")
    df.show()
    return df
#Transformation do not change old data frame but return new df
def trans(df):
    print("printing Schema:Show strucutre Understand column types \n ")
    df.printSchema()
    
    print("Reduct data size \n")
    df.select("Name").show()
    df.show()

    print("filtering can use df.where also \n")
    df.filter(df.No>1).show()

    print("Modifying coloumns values \n")   
    df.withColumn("No",df.No*10).show()
    
    print("remove deuplicate")
    df.distinct().show()
    df.dropDuplicates().show #remove duplicates
    df.orderBy("No", ascending=False) #order
    df.groupBy("Name").count() #group by
    df.groupBy("Name").agg(avg("No")) #aggregate

   # df1.join(df2, "id", "inner") #join trwo tables
    df.count() #count rows
    df.first() #first rowc
    df.take(5) #first n rows
    df .describe().show() #mean min max summary 
    df.na.fill()  #handle null values

    df.cache() #store in memory
    df.repartition() #control partition

def learnjoins(spark):
        data2 = [
        (1, "CJS","LNCT"),
        (2,"CJS","DAVV"),
        (3,"stm", "IIT"),
        (3,"LDL","Nit")
        ]
        coloumns2=["No" , "School" ,"College"]

        df2= spark.createDataFrame(data2,coloumns2)
        print("Data frame created df2 ")
        return df2

def main():
    """
    Main Function
    """
    spark = newSession()

    df = databoii(spark)

    # trans(df)

    print("LEarning joins")
    df2=learnjoins(spark)
    df.join(df2,on="No",how="inner").show()#inner join
    df.join(df2,on="No",how="left_semi").show()#left semi join 

if __name__ == "__main__":
    main()
    #Run main() only when this file is executed directly, NOT when imported.”