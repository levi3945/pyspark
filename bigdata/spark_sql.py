#1.准备工作
#（1）导入包
import os
os.environ['PYSPARK_PYTHON'] = "D:/develop/python/python3.10.10/python.exe"
os.environ['HADOOP_HOME'] = "D:/develop/bigdata/hadoop-3.0.0"

import pyspark
from pyspark.sql import SparkSession
import findspark
findspark.init()

#（2）创建SparkSession实例
spark = SparkSession.builder.master("local[*]").appName("test").enableHiveSupport().getOrCreate()


#2.数据导入
#(1)创建spark的DataFrame
# df = sc.createDataFrame(data=[['kk',17],['hh',18]],schema=['name','age'])
df = spark.read.csv("D:/学校/日常数据/data.csv",inferSchema=True,sep=",",header=True)
# df = spark.read.json("D:/学校/日常数据/data.json")
# df = spark.read.text("D:/学校/日常数据/data.txt")
# df.show(3)
#(2)注册临时表
df.createOrReplaceTempView("test")
# df.show(3)
# df.printSchema()
print(df.tail(3))
print(df.columns)
print(df.dtypes)
# (3)使用spark.sql
#单行用" "
# spark.sql("select * from test").show(5)
#多行用""" """
# spark.sql("""
# select * from test
# where height > 170
# """).show(5)

#或者从hive中导入表
#(2)创建数据库
# spark.sql("create database if not exists scv")
# spark.sql("show databases").show()
# #(3)创建表
# spark.sql("""
# create table if not exists  scv.test(
# id int,
# name string,
# age int)
# row format delimited
# fields terminated by ','
# """
#           )
# spark.sql("show tables in scv").show()
# #(4)数据导入
# spark.sql("load data local inpath 'D:/学校/日常数据/data.csv' into table scv.test")


#3.数据导出
#(1)csv
#park.sql("select * from test where height > 180").write.csv("D:/学校/日常数据/pyspark/sc_result1",header= True)
#(2)txt 仅支持一列数据，且为字符串格式
# spark.sql("select * from test where height > 180").rdd.saveAsTextFile("D:/学校/日常数据/pyspark/sc_result2")
#(3)json
# spark.sql("select * from test where height > 180").write.json("D:/学校/日常数据/pyspark/sc_result3")
#(4)parquet 存储空间小 读取快
# spark.sql("select * from test where height > 180").write.parquet("D:/学校/日常数据/pyspark/sc_result4")
#(5)分区存储 分文件夹存储 不能用记事本打开
# spark.sql("select * from test where height > 180").write.partitionBy("education").format("parquet").save("D:/学校/日常数据/pyspark/sc_result5_par")
#(6)hive
# spark.sql("select * from test where height > 180").write.saveAsTable("scv.test_bucket")


#关闭saprk
#sc.stop()
