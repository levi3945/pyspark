
from pyspark.sql import SparkSession

# 第一步 配置SparkSession
spark = SparkSession.builder.master("local[2]").appName("test1").config(
    "spark.sql.shuffle.partitions", 2).getOrCreate()

#第二步 配置数据源

# df = spark.read.json("../data/people.json")
# df.createOrReplaceTempView("person")
# rsDf = spark.sql("select * from person")
# rsDf.show()
#
# # 第二个需求：求每一个年龄的人数
# spark.sql("""
#     select sum(age) sumage from person
# """).show()
#
# # 第三步
# spark.stop()
