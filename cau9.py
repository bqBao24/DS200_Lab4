from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count, avg, col

spark = SparkSession.builder.appName("cau9").getOrCreate()

df_orders = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Orders.csv")
df_items = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Order_Items.csv")

df_order_totals = df_items.withColumn("Item_Total", col("Price") + col("Freight_Value")).groupBy("Order_ID").agg(sum("Item_Total").alias("Order_Value"))
df_customer_orders = df_orders.join(df_order_totals, on="Order_ID", how="inner")

df_customer_analysis = df_customer_orders.groupBy("Customer_Trx_ID").agg(
    count("Order_ID").alias("So_luong_don_hang"),
    avg("Order_Value").alias("Gia_tri_trung_binh_don")
)

print("Nhóm khách hàng dựa trên số lượng đơn hàng, giá trị trung bình của đơn hàng và tần suất mua sắm:")
df_customer_analysis.show()