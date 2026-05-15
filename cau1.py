from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("bai1").getOrCreate()

df_orders = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Orders.csv")
df_customers = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Customer_List.csv")
df_items = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Order_Items.csv")
df_products = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Products.csv")
df_reviews = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Order_Reviews.csv")

print('bảng order')
df_orders.printSchema()
df_orders.show(5)

print('bảng customer')
df_customers.printSchema()
df_customers.show(5)

print('bảng item')
df_items.printSchema()
df_items.show(5)

print('bảng product')
df_products.printSchema()
df_products.show(5)

print('bảng review')
df_reviews.printSchema()
df_reviews.show(5)