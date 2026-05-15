from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, col

spark = SparkSession.builder.appName("cau5").getOrCreate()
df_reviews = spark.read.option("header", "true").option("inferSchema", "true").option("sep", ";").csv("Data/Order_Reviews.csv")

df_cleaned_reviews = df_reviews.na.drop(subset=["Review_Score"]).filter(df_reviews["Review_Score"].between(1, 5))

avg_score = df_cleaned_reviews.select(avg("Review_Score")).collect()[0][0]
df_score_counts = df_cleaned_reviews.groupBy("Review_Score").count().orderBy("Review_Score")

print(f"Điểm đánh giá trung bình:{avg_score}")
print("Số lượng đánh giá theo từng mức điểm")
df_score_counts.show()