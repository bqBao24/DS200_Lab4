from pyspark.sql import SparkSession
from pyspark.sql.functions import count, avg, desc

spark = SparkSession.builder.appName("cau7").getOrCreate()

df_items = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Order_Items.csv")
df_reviews = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Order_Reviews.csv")

df_reviews_clean = df_reviews.na.drop(subset=["Review_Score"]).filter(df_reviews["Review_Score"].between(1, 5))
df_combined = df_items.join(df_reviews_clean, on="Order_ID", how="inner")


df_product_stats = df_combined.groupBy("Product_ID").agg(
    count("Product_ID").alias("So_luong_ban"),
    avg("Review_Score").alias("Diem_trung_binh")
)

print("Điểm đánh giá cho từng sản phẩm")
df_product_stats.show()

top_product = df_product_stats.orderBy(desc("So_luong_ban")).limit(1)
print("Sản phẩm có số lượng bán ra cao nhất")
top_product.show()