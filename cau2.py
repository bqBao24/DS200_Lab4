from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("cau2").getOrCreate()

df_orders = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Orders.csv")
df_customers = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Customer_List.csv")
df_items = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Order_Items.csv")

total_orders = df_orders.count()
total_customers = df_customers.select("Customer_Trx_ID").distinct().count()
total_sellers = df_items.select("Seller_ID").distinct().count()

print(f"Tổng số đơn hàng: {total_orders}")
print(f"Số lượng khách hàng: {total_customers}")
print(f"Số lượng người bán: {total_sellers}")