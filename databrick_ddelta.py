%sql
show tables in default
describe extended sales_parquet
update default.sales_parquet set amount = 0 where trx_id = '1734117021'


df_sales.write.format("delta").mode("overwrite").option("path", "/data/output/sales_delta_1/").saveAsTable("sales_delta")

%sql
describe history sales_delta

df_new.write.format("delta").mode("append").option("mergeSchema", True).option("path", "/data/output/sales_delta_1/").saveAsTable("sales_delta")


# Reading Delta Table using Delta libraries
from delta import DeltaTable
dt = DeltaTable.forName(spark, "sales_delta")
display(dt.history())
DeltaTable.isDeltaTable(spark, "/data/output/sales_delta_1")
DeltaTable.convertToDelta(spark, "parquet.`/data/output/sales_parquet_1`") #parquet is converted as delta not delta table is created

%sql
CONVERT TO DELTA sales_parquet # this create delta table 

#partition by example
df_parquet.write.format("parquet").mode("overwrite").partitionBy("vendor_id").option("path", "/data/input/nyctaxi/partitioned/").saveAsTable("nyctaxi_partitioned")
display(dbutils.fs.ls("/data/input/nyctaxi/partitioned/"))

#file save per vendor_id per folder
#dbfs:/data/input/nyctaxi/partitioned/vendor_id=CMT/	vendor_id=CMT/	0	0
#dbfs:/data/input/nyctaxi/partitioned/vendor_id=DDS/	vendor_id=DDS/	0	0
#dbfs:/data/input/nyctaxi/partitioned/vendor_id=VTS/	vendor_id=VTS/	0	0


read_files(
  'dbfs:/databricks-datasets/online_retail/data-001/data.csv',
  header => true,
  format => 'csv'
)