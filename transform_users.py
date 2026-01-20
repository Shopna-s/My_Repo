# Databricks notebook source
# Databricks notebook source

from pyspark.sql.functions import upper, col

# Sample source data
df = spark.createDataFrame(
    [(1, "alice", "active"),
     (2, "bob", "inactive"),
     (3, "charlie", "active")],
    ["user_id", "user_name", "status"]
)

# Simple transformation
df_transformed = df.withColumn(
    "user_name_upper",
    upper(col("user_name"))
)

df_transformed.show()
