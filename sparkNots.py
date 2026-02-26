from pyspark.sql import SparkSession
from pyspark.sql.window import Window
from pyspark.sql.functions import row_number
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType
from pyspark.sql.functions import col, when, isnan, count, sum, avg, max, min, mean, expr

spark=sparkSession.builder.appName.getOrCreate()

df=spark.read.csv("",inferSchema=True,header=True)

df.printSchema() 
#root
# |-- id: long (nullable = true)
# |-- name: string (nullable = true)
# |-- salary: double (nullable = true)

df.describe().show()
df.columns #['id', 'name', 'salary']
df.dtypes #[('id', 'bigint'), ('name', 'string'), ('salary', 'double')]
df.count()
df.show()

df.describe().show() #will show mean median variance stuff
df.withColumn() #add new column

df.na.drop(how='any')  # same as above
df.na.drop(how='all')  # drop rows only if *all* values are null

df.na.fill(0)  # fills all numeric columns with 0
df.na.fill({'age': 25, 'salary': 30000})  # column-specific

df.na.replace(['NA', 'null'], None)  # replaces 'NA' or 'null' strings with None (null) oubt

df.filter(df.dep=='IT')

df.filter((df.age >= 25) & (df.age <= 35)).show() # SQL: WHERE age BETWEEN 25 AND 35

df.filter(df.name.isNotNull()).show()

df.groupBy("department").count().show() # SQL: SELECT department, COUNT(*) FROM employees GROUP BY department;

df.groupBy("department").agg({"age": "max", "age": "min"}).show() # SQL: SELECT department, MAX(age), MIN(age) FROM employees GROUP BY department;

#*agg allows multiple

df.groupBy("department").agg( 
    avg("salary").alias("avg_salary"), #alias equivalent to as in sql
    max("salary").alias("max_salary")
).show()

df = df.groupBy(
    col("date"),
    col("airport")
).agg(
    sum(col("amount")).alias("revenue_flight_day")
)
'''
input
| date       | airport | amount |
| ---------- | ------- | ------ |
| 2026-02-01 | BLR     | 100    |
| 2026-02-01 | BLR     | 200    |
| 2026-02-01 | DEL     | 300    |
output
| date       | airport | revenue_flight_day |
| ---------- | ------- | ------------------ |
| 2026-02-01 | BLR     | 300                |
| 2026-02-01 | DEL     | 300                |

'''


#how to create df in pyspark with 
data = [("Alice", 25, "Delhi"), ("Bob", 30, "Mumbai")]
schema=StructType([StructField("id",IntegerType(),True)]) #StructField(name, dataType, nullable)

df = spark.createDataFrame(data, schema)
data = [(1, "Alice", 25), (2, "Bob", 30), (3, "Charlie", 22)]
df = spark.createDataFrame(data, ["id", "name", "age"])
df.show()
df.select("Name").show()

# 🔹 Primitive Types: StringType(), IntegerType(), LongType(), ShortType(), FloatType(), DoubleType(), BooleanType(), ByteType(), BinaryType(), NullType()
# 🔸 Date/Time Types: DateType(), TimestampType()
# 🔹 Complex Types: ArrayType(elementType), MapType(keyType, valueType), StructType(fields)

df.select("col1","col2") #return col1 and col2
df.collect() # non lazy load  To retrieve all rows from the DataFrame as a list of Row objects.
df.take(n) #collect but n
#collect output 
#[Row(id=1, name='Alice', age=25),
#Row(id=2, name='Bob', age=30),
#Row(id=3, name='Charlie', age=28)]

df.distinct() # all distinct row

window_spec = Window.partitionBy("department").orderBy(col("salary").desc()) #window function in spark
df.withColumn("rank", row_number().over(window_spec)).show()

window_spec = Window \
    .orderBy("order_date") \
    .rowsBetween(Window.unboundedPreceding, Window.currentRow) #without this no running sum only total sum per partition every row

df.withColumn(
    "running_sum",
    sum("amount").over(window_spec)
).show()

'''
| order_date | amount | running_sum |
| ---------- | ------ | ----------- |
| 2026-01-01 | 100    | 100         |
| 2026-01-01 | 200    | 300         |
| 2026-01-05 | 50     | 350         |

| order_date | amount | running_sum | without rowsBetween(Window.unboundedPreceding, Window.currentRow)
| ---------- | ------ | ----------- |
| 2026-01-01 | 100    | 300         |
| 2026-01-01 | 200    | 300         |
| 2026-01-05 | 50     | 350         |

| order_date | amount | running_sum | with 
| ---------- | ------ | ----------- |
| 2026-01-01 | 100    | 100         |
| 2026-01-01 | 200    | 300         |
| 2026-01-05 | 50     | 350         |


'''


def categorize(age): #udf in spark
    return "Adult" if age >= 18 else "Child"
udf_categorize = udf(categorize, StringType())
df = df.withColumn("category", udf_categorize(col("age")))

#Spark is written in JVM (Scala/Java), but PySpark runs in Python.
#When you use a Python UDF, Spark must:
#1. Serialize data from JVM to Python.
#2. Execute the UDF in the Python process.
#3. Serialize results back to JVM.
#This cross-language overhead adds a lot of latency.

#SQL Integration
df.createOrReplaceTempView("people") #used to register a DataFrame as a temporary table (view) so you can query it using Spark SQL.
result=spark.sql("SELECT name, age FROM people WHERE age > 30") #same people table we created above from df
df.write.saveAsTable("people")

#| Feature         | `createOrReplaceTempView`                            | `saveAsTable`                                   |
#| --------------- | ---------------------------------------------------- | ----------------------------------------------- |
#| **Persistence** | Only for current session. Deleted when session ends. | Permanent (saved in Hive metastore or catalog). |
#| **Storage**     | In-memory only.                                      | Stored in external storage (e.g., HDFS, S3).    |
#| **Good for**    | Temporary exploration, quick SQL queries.            | Persistent data sharing across sessions.        |


#Save / Write
df.write.csv("output_path")
df.write.how("append").csv() #append,overwrite,ignore
df.write.parquet("output_path")
df.write.format("orc").option("path", "/tmp/people_table").saveAsTable("people_table")


df.dropDuplicates(["column_name"])
df.cache()
df = df.repartition(4)  # Increase partitions
df = df.coalesce(1)     # Reduce partitions

#Joins
df1.join(df2, on="id", how="inner")
df1.join(df2, df1.id == df2.id, "left_outer")

#isnan() isNull()

df.head(5)  # Returns top 5 Row objects
df.limit(5).show()  # Shows top 5 rows as table
df.schema  # Returns StructType schema
df.toPandas()  # Convert to Pandas DataFrame (only for small datasets!)

#only use rdd when their is no schema in data
#| Feature         | RDD                           | DataFrame                       |
#| --------------- | ----------------------------- | ------------------------------- |
#| **Abstraction** | Low-level                     | High-level                      |
#| **Schema**      | No                            | Yes                             |
#| **Performance** | Slower (no optimization)      | Faster (Catalyst + Tungsten)    |
#| **Ease of Use** | Functional API                | SQL-like API                    |
#| **Type Safety** | Yes (Scala)                   | No (runtime checks)             |
#| **Use Cases**   | Unstructured data, custom ops | Structured data, ETL, analytics |

# Creating an RDD
rdd = spark.sparkContext.parallelize([
    (1, "Alice", 25),
    (2, "Bob", 30),
    (3, "Charlie", 22)
])

# Get only names
rdd_names = rdd.map(lambda x: x[1])
#rdd.map(func)            # func runs for EVERY row
#rdd.mapPartitions(func) # func runs ONCE per partition
print(rdd_names.collect())  # ['Alice', 'Bob', 'Charlie']
rdd1 = sc.parallelize([1, 2, 3])
rdd2 = sc.parallelize(["a", "b", "c"])
rdd1.zip(rdd2).collect() #[(1, 'a'), (2, 'b'), (3, 'c')]

# Split names into characters
rdd_chars = rdd.flatMap(lambda x: list(x[1])) 
#list("spark") → ['s', 'p', 'a', 'r', 'k']
#flatMap = ['A','l','i','c','e','B','o','b', ...]
#Map = [['A','l','i','c','e'],['B','o','b'], . . .]
print(rdd_chars.collect())  # ['A','l','i','c','e','B','o','b', ...]

rdd_kv = spark.sparkContext.parallelize([
    ('Alice', 25), ('Bob', 30), ('Alice', 27)
])

# Group values by key
grouped = rdd_kv.groupByKey().mapValues(list)
#rdd.groupByKey() works on pair rdd e.g 
print(grouped.collect())  # [('Alice', [25, 27]), ('Bob', [30])]

# Sum values by key
summed = rdd_kv.reduceByKey(lambda a, b: a + b)
print(summed.collect())  # [('Alice', 52), ('Bob', 30)]

# Filtering RDD
rdd_filtered = rdd.filter(lambda x: x[2] > 24)
print(rdd_filtered.collect()) #print as list 
print(rdd_filtered) # PythonRDD[3] at RDD at PythonRDD.scala:53

# Sort by age rdd
sorted_rdd = rdd.sortBy(lambda x: x[2], ascending=False)
print(sorted_rdd.collect())  # [(2, 'Bob', 30), (1, 'Alice', 25), (3, 'Charlie', 22)]

#Remove duplicates. rdd
rdd_dup = spark.sparkContext.parallelize([1,2,2,3,3,3])
print(rdd_dup.distinct().collect())  # [1,2,3]

#Count / CountByValue rdd
print(rdd.count())  # 3
print(rdd_dup.countByValue())  # {1:1, 2:2, 3:3}

#Take / First / Top RDD
print(rdd.take(2))  # [(1, 'Alice', 25), (2, 'Bob', 30)]
print(rdd.first())   # (1, 'Alice', 25)
print(rdd.top(2, key=lambda x: x[2]))  # [(2, 'Bob', 30), (1, 'Alice', 25)]

#Union / Intersection / Subtract
rdd1 = spark.sparkContext.parallelize([1, 2, 3])
rdd2 = spark.sparkContext.parallelize([3, 4, 5])

print(rdd1.union(rdd2).collect())       # [1,2,3,3,4,5]
print(rdd1.intersection(rdd2).collect()) # [3]
print(rdd1.subtract(rdd2).collect())    # [1,2]


# Sum of ages
# reduce is an action that combines all elements of an RDD using a function. 
total_age = rdd.map(lambda x: x[2]).reduce(lambda a, b: a + b)
print(total_age)  # 77

# Step 1: add a salted key
df = df.withColumn("salt_key", floor(rand() * n).cast("int"))

# Step 2: shuffle by repartition on salt_key
shuffled_df = df.repartition(n, col("salt_key"))

data = [(1, ["apple", "banana", "orange"]),
        (2, ["grape", "melon"])]

df = spark.createDataFrame(data, ["id", "fruits"])
df_exploded = df.withColumn("fruit", explode(df.fruits))

#results
#+---+-------------------+------+
#|id |fruits             |fruit |
#+---+-------------------+------+
#|1  |[apple, banana, orange]|apple |
#|1  |[apple, banana, orange]|banana|
#|1  |[apple, banana, orange]|orange|
#|2  |[grape, melon]     |grape |
#|2  |[grape, melon]     |melon |
#+---+-------------------+------+

#What is a Cross Join?
#A cross join (also called Cartesian join) is a type of SQL/PySpark join that returns every combination of rows from two DataFrames/tables.

#Partitioning vs Bucketing
#Partitioning

#Splits data into separate physical directories based on a column.

#Great for queries that filter on that column.

#Downside → Too many partitions can create small files problem.
#📌 Example: partitioning by country
#/data/customers/country=IN/...
#/data/customers/country=US/...
#/data/customers/country=UK/...
#Bucketing
#
#Divides data into fixed number of files (buckets) based on hashing a column.
#
#Stored inside a single partition directory.
#
#Helps in joins and groupBy on the bucketed column because Spark knows the distribution.
#
#Unlike partitioning, bucket count must be specified.
#
#📌 Example: bucketing on customer_id into 8 buckets:
#/data/orders/part-00000
#/data/orders/part-00001
#...
#/data/orders/part-00007

# Save DataFrame partitioned by "country"
df.write \
  .mode("overwrite") \
  .partitionBy("country") \
  .parquet("/mnt/data/customers_partitioned")

# Save DataFrame bucketed by customer_id into 8 buckets
df.write \
  .mode("overwrite") \
  .bucketBy(8, "customer_id") \
  .sortBy("customer_id") \
  .saveAsTable("bucketed_customers") # will save as parquet table
# Write DataFrame to Parquet
df.write.mode("overwrite").parquet("/mnt/data/customers_parquet")
#Parquet vs CSV
#
#CSV → Row-based, plain text, large size, no schema.
#
#Parquet → Columnar, compressed, smaller, stores schema, faster for big data analytics.
#Columnar Format
#
#Data is stored column by column (not row by row).
#
#Example: values of column age are stored together → better compression & faster analytics.
#
#Efficient Storage
#
#Highly compressed → reduces disk usage.
#
#Built-in support for compression codecs (Snappy, Gzip, etc.).
#
#Schema-aware
#
#Stores the schema (column names, types) inside the file → self-describing.
#
#Splittable
#
#Spark/Hadoop can read Parquet in parallel by splitting the file → distributed processing friendly
#
#Optimized for Analytics
#
#Good for read-heavy analytical queries (OLAP).
#
#Fast for queries like SELECT AVG(sales) WHERE country='US'.

df.filter(col("Name").like("A%")).show()     # starts with A
df.filter(col("Name").rlike("^[BC]")).show() # regex starts with B or C

sc = SparkContext("local", "App")

#accumulator
#An accumulator is a shared variable that can be incremented (or added to) across multiple Spark tasks.
#Only the driver can read its value.
#Tasks running on executors can update it, but cannot read it.
#Useful for global counters, sums, or metrics during a Spark job.

acc = sc.accumulator(0)

rdd = sc.parallelize([1, 2, 3, 4])
rdd.foreach(lambda x: acc.add(x))

print("Accumulator value:", acc.value)  # Output: 10

#broadcast
broadcastVar = sc.broadcast([1, 2, 3, 4, 5])

rdd = sc.parallelize([1, 2, 3, 4, 5, 6, 7])
result = rdd.filter(lambda x: x in broadcastVar.value).collect()
print(result)  # [1, 2, 3, 4, 5]


spark.conf.set(
    "fs.azure.account.key.<STORAGE_ACCOUNT>.dfs.core.windows.net",
    "<STORAGE_ACCOUNT_KEY>"
)

df = spark.read.parquet("abfss://<CONTAINER>@<STORAGE_ACCOUNT>.dfs.core.windows.net/<path>")
df.show()

spark.conf.set("fs.azure.account.auth.type.<STORAGE_ACCOUNT>.dfs.core.windows.net", "OAuth")
spark.conf.set("fs.azure.account.oauth.provider.type.<STORAGE_ACCOUNT>.dfs.core.windows.net", 
               "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider")
spark.conf.set("fs.azure.account.oauth2.client.id.<STORAGE_ACCOUNT>.dfs.core.windows.net", "<CLIENT_ID>")
spark.conf.set("fs.azure.account.oauth2.client.secret.<STORAGE_ACCOUNT>.dfs.core.windows.net", "<CLIENT_SECRET>")
spark.conf.set("fs.azure.account.oauth2.client.endpoint.<STORAGE_ACCOUNT>.dfs.core.windows.net", 
               "https://login.microsoftonline.com/<TENANT_ID>/oauth2/token")

df = spark.read.csv("abfss://<CONTAINER>@<STORAGE_ACCOUNT>.dfs.core.windows.net/data/file.csv", header=True)
df.show()

#bcg interview ques

#1.1 start_time>end_time add true false col
df=df.withColumn("verify_time",col(start_time)<col(end_time))
#1.2 approx quartile
columns_to_check=['col1','col2']
for column in columns_to_check:
        quantiles = dataframe.approxQuantile(column, [0.25, 0.75], 0.01)
        Q1 = quantiles[0]
        Q3 = quantiles[1]
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR

        dataframe = dataframe.filter(
            (col(column) >= lower_bound) & (col(column) <= upper_bound)
        )

# Ques 2.1 join df and return certain col
df=df.join(df1,on='id',how="inner") 
df = df.join(df1, col("df1.id1") == col("df.id"), how="inner")

# 2.2 agg function use
driver_aggregates_df = rides_df.groupBy("driver_id").agg(
        round(sum("fare_amount"), 4).alias("total_revenue"),
        round(avg("fare_amount"), 4).alias("average_fare"),
        round(sum("distance"), 4).alias("total_distance")
    )
spec = Window.partitionBy(col("col1")).order(col("col2").desc())
df=df.withColumn("rank",rank().over(spec))

#when otherwise
df_with_category = df.withColumn(
    "category",
    when(col("age") >= 18, "Adult").otherwise("Minor") #you can use 2 whenif 3 conditions   
)

from pyspark.sql.functions import split

# Read entire line as a single column
df = spark.read.text("file.csv")

# Split using regex: comma OR pipe OR tab
#id|name,age\tsalary
#1|Alice,30\t5000
#2|Bob,25\t6000
#Why the Column is Called "value"
#spark.read.text() is a very low-level reader.
#It doesn't know about delimiters or structured data like CSV.
#Spark just reads each line as a raw text string and automatically names that column value.

df = df.withColumn(
    "fields",
    split(df["value"], "[,|\\t]")  # matches ',', '|' or tab
)
df.show(truncate=False)

df = df.selectExpr(
    "fields[0] as id",
    "fields[1] as name",
    "fields[2] as age",
    "fields[3] as salary"
)
# selectExpr alternative
df_final = (
    df_split.withColumn("id", col("fields")[0])
            .withColumn("name", col("fields")[1])
            .withColumn("age", col("fields")[2])
            .withColumn("salary", col("fields")[3])
)

data = [
    (1, ["apple", "banana", "cherry"]),
    (2, ["orange", "kiwi"]),
    (3, None)  # test null handling
]

df = spark.createDataFrame(data, ["id", "fruits"])
df.show(truncate=False)

df_explode = df.withColumn("fruit", explode("fruits"))
df_explode.show()

#+---+------------------------+------+
#|id |fruits                  |fruit |
#+---+------------------------+------+
#|1  |[apple, banana, cherry] |apple |
#|1  |[apple, banana, cherry] |banana|
#|1  |[apple, banana, cherry] |cherry|
#|2  |[orange, kiwi]          |orange|
#|2  |[orange, kiwi]          |kiwi  |
#+---+------------------------+------+

df_posexplode = df.withColumn("pos", posexplode("fruits"))
df_posexplode.show()

df_posexplode = df.select("id", posexplode("fruits").alias("index", "fruit"))
#+---+------------------------+---+------+
#|id |fruits                  |pos|col   |
#+---+------------------------+---+------+
#|1  |[apple, banana, cherry] |0  |apple |
#|1  |[apple, banana, cherry] |1  |banana|
#|1  |[apple, banana, cherry] |2  |cherry|
#|2  |[orange, kiwi]          |0  |orange|
#|2  |[orange, kiwi]          |1  |kiwi  |
#+---+------------------------+---+------+

df_explode_outer = df.withColumn("fruit", explode_outer("fruits"))
df_explode_outer.show()

#+---+------------------------+------+
#|id |fruits                  |fruit |
#+---+------------------------+------+
#|1  |[apple, banana, cherry] |apple |
#|1  |[apple, banana, cherry] |banana|
#|1  |[apple, banana, cherry] |cherry|
#|2  |[orange, kiwi]          |orange|
#|2  |[orange, kiwi]          |kiwi  |
#|3  |null                    |null  |
#+---+------------------------+------+

df=spark.range(start, end, step, numPartitions)

# Step 1: Clean filename (remove +, -, :)
df_cleaned = df.withColumn(
    "cleaned_filename",
    regexp_replace(col("filename"), "[+\\-:]", "")
)

# Step 2: Check if it already has a valid extension
df_final = df_cleaned.withColumn(
    "final_filename",
    when(
        col("cleaned_filename").rlike("(?i)\\.(jpg|jpeg|png)$"), #regex pattern matching
        col("cleaned_filename")
    ).otherwise(
        concat(col("cleaned_filename"), lit("."), col("extension"))
    )
)

df_final.show(truncate=False)

concat(col("cleaned_filename"), lit("."), col("extension"))

# Read from Kafka
df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "test-topic") \
    .load()

# Kafka data comes in as binary, so we cast it to string
messages = df.selectExpr("CAST(value AS STRING) as message")