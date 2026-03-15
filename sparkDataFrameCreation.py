#spark data frame creation:

from pyspark.sql import SparkSession
from pyspark.sql import functions as f

spark = SparkSession.builder.getOrCreate()

data = [(1,'Mahesh','Gannavaram'),(2,'Rajesh','Hyderabad'),(3,'suresh','nagapur')]

schema = ['id','Name','Adress']

data_info = spark.createDataFrame(data,schema)

data_info.show()
