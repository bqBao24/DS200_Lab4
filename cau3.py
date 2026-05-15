from pyspark.sql import SparkSession
from pyspark.sql.functions import desc

spark = SparkSession.builder.appName("cau3").getOrCreate()

df_orders = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Orders.csv")
df_customers = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Customer_List.csv")


df_joined = df_orders.join(df_customers, on="Customer_Trx_ID", how="inner")
df_country_analysis = df_joined.groupBy("Customer_Country").count().orderBy(desc("count"))

print("Thống kê số lượng đơn hàng giảm dần theo quốc gia:")
df_country_analysis.show()