from pyspark.sql import SparkSession
from pyspark.sql.functions import year, month, desc, asc

spark = SparkSession.builder.appName("cau4").getOrCreate()

df_orders = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Orders.csv")

df_time_analysis = df_orders.select(
    year("Order_Purchase_Timestamp").alias("Year"),
    month("Order_Purchase_Timestamp").alias("Month")
).groupBy("Year", "Month").count()

df_result = df_time_analysis.orderBy(asc("Year"), desc("Month"))

print("Phân tích số lượng đơn hàng theo năm tăng dần, tháng giảm dần:")
df_result.show()