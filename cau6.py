from pyspark.sql import SparkSession
from pyspark.sql.functions import year, sum, col

spark = SparkSession.builder.appName("cau6").getOrCreate()

df_orders = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Orders.csv")
df_items = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Order_Items.csv")
df_products = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Products.csv")

df_orders_2024 = df_orders.filter(year("Order_Purchase_Timestamp") == 2024)
df_joined = df_orders_2024.join(df_items, on="Order_ID", how="inner").join(df_products, on="Product_ID")

df_result = df_joined.withColumn("Revenue", col("Price") + col("Freight_Value")).groupBy("Product_Category_Name").agg(sum("Revenue").alias("Total_Revenue"))

print('Doanh thu trong năm 2024 và nhóm thoe doanh mục sản phẩm')
df_result.show()