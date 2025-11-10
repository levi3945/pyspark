#1.准备工作
#（1）导入包
from pyspark import SparkConf , SparkContext
#告诉spark程序，使用哪个python解释器
import os
os.environ['PYSPARK_PYTHON'] = "D:/develop/python/python3.10.10/python.exe"
os.environ['HADOOP_HOME'] = "D:/develop/bigdata/hadoop-3.0.0"

from pyspark.sql.functions import substring, split

import findspark
findspark.init()


#（2）创建SparkConf类对象 配置(运行模式，应用名称)
conf = SparkConf().setMaster("local[*]").setAppName("test1")
#基于SparkConf创建SparkContext类对象
sc = SparkContext(conf=conf)
#查看相关信息
# print(sc.pythonVer)
# print(sc.version)
# print(sc.master)
# print(sc.sparkUser())
# print(sc.appName)
# print(sc.defaultParallelism)
# print(sc.defaultMinPartitions)
# print(sc.uiWebUrl)

#2.数据处理
# ###############################################step1 数据读取/得到rdd对象
#1.用parallelize方法创建RDD
rdd = sc.parallelize([1,2,3,4,5,6,7,8,9,10],2)
print(rdd.glom().collect())
# rdd1 = sc.parallelize(["hello world","hello spark", "hello python"])
# rdd2 = sc.parallelize({1:'a',2:'b',3:'c',4:'d',5:'e',6:'f',7:'g',8:'h',9:'i',10:'j'})
# print(rdd.collect())
# print(rdd1.collect()) #字符串会分割
# print(rdd2.collect()) #字典只读取key
#2.用textFile创建读取文件RDD
# rdd3 = sc.textFile("D:/学校/日常数据/data.csv",2)
# print(rdd3.collect())


###############################################step2 数据处理/rdd成员方法

#1.map方法 map里传入一个自定义函数或使用lamda函数
# def fun(data):
#     return data*data
# rdd4 = rdd.map(fun)
# rdd5 = rdd.map(lambda x:x*10).map(lambda x:x+10) #lambda 传入参数：传出参数
# print(rdd1.collect())

#2.flatMap方法 扁平化，解除嵌套，其余计算逻辑和map方法一模一样
# rdd6 = rdd1.flatMap(lambda x:x.split(" "))
# rdd7 = rdd1.map(lambda x:x.split(" "))
# print(rdd6.collect())
# print(rdd7.collect())

# #3.reduceByKey方法 对于二元元组，自动根据key进行分组，同事可以根据逻辑对value计算
rdd8 = sc.parallelize([("man",1),("man",2),("woman",3),("woman",4)])
rdd9 = rdd8.reduceByKey(lambda a,b:a+b) #这里a,b是val的值的计算逻辑
print(rdd9.collect())

#4.filter方法 过滤想要的数据(判断是否为true)进行保留 传入一个函数
# rdd3 = rdd.filter(lambda x:x%2==0)
# print(rdd3.collect())

#5.distinct方法 去重 无需传参
# rdd = sc.parallelize([1,2,3,4,5,5,5,5])
# rdd1 = rdd.distinct()
# print(rdd1.collect())

#6.sortBy方法 排序 传入三个参数(函数(返回排序的那一列数据），是否升序，分区数)
# rdd = sc.parallelize([(4,"d"), (5,'e'), (6,'f'), (7,'g'), (8,'h'),(1,'a'),(2,'b')])
# rdd1 = rdd.sortBy(lambda x:x[1],ascending=False,numPartitions=2)
# print(rdd1.collect())

###############################################step3 数据输出 python对象/文件 转换算子

#1.collect算子 获取各个分区的数据到driver中形成一个list对象
# rdd = sc.parallelize([1,2,3,4,5,6,7,8,9,10])
# print(rdd.collect())
# print(type(rdd.collect()))
#
# #2.reduce算子 对rdd数据按照逻辑即兴聚合 传入一个函数参数 计算两两累加
# print(rdd.reduce(lambda a,b:a+b))
#
# #3.take算子 获取rdd数据中前n个元素 返回成list 传入一个数字
# print(rdd.take(3))
#
# #4.count算子 获取rdd数据中元素个数 无需传参
# print(rdd.count())
#
# #5.saveAsTextFile算子 将数据保存为文本文件 传入一个路径参数 (需要配置hadoop依赖)
# rdd1 = sc.parallelize([1,2,3,4,5,6,7,8,9,10],1) #分区数设置
# rdd2 = sc.parallelize([(1,'a'),(2,'b'),(3,'c'),(4,'d'),(5,'e'),(6,'f'),(7,'g'),(8,'h'),(9,'i'),(10,'j')],1)
# rdd3 = sc.parallelize([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
# rdd1.saveAsTextFile("D:/学校/日常数据/pyspark_output/pyspark_output1")
# rdd2.saveAsTextFile("D:/学校/日常数据/pyspark_output/pyspark_output2")
# rdd3.saveAsTextFile("D:/学校/日常数据/pyspark_output/pyspark_output3")
# #若要保存到hdfs中：增加集群NameNode的主机名，和端口通常是8020或9000。

#
#








#########################################################案例1.词频统计
# rdd = sc.textFile("C:/Users/小原/Desktop/hero.txt")
# rdd1 = rdd.flatMap(lambda x:x.split(" "))
# rdd2 = rdd1.map(lambda x:(x,1)) #########  将一个单词变成一个元组
# rdd3 = rdd2.reduceByKey(lambda a,b:a+b)
# print(rdd3.collect())

#########################################################案例2.单词统计
# data = [
# {"id": "1", "timestamp": "2019-05-08T01:03:00Z", "category": "平板电脑", "areaName": "北京", "money": "1450"},
# {"id": "2", "timestamp": "2019-05-08T01:01:00Z", "category": "手机", "areaName": "北京", "money": "1450"},
# {"id": "3", "timestamp": "2019-05-08T11:09:00Z", "category": "手机", "areaName": "北京", "money": "8412"},
# {"id": "4", "timestamp": "2019-05-08T01:03:00Z", "category": "电脑", "areaName": "上海", "money": "1513"},
# {"id": "5", "timestamp": "2019-05-08T01:03:00Z", "category": "家电", "areaName": "北京", "money": "1550"}
# ]
# rdd = sc.parallelize(data)
# rdd1 = rdd.map(lambda x : (x["id"],int(x["money"])))
# rdd2 = rdd1.reduceByKey(lambda a,b:a+b)
# rdd3 = rdd2.sortBy(lambda x :x[1],ascending=False,numPartitions=1)
# print(rdd3.collect())
#
# rdd4 =rdd.map(lambda x:(x["category"],x["areaName"])).filter(lambda x:x[1] == "北京").distinct().map(lambda x : x[0])
# print(rdd4.collect())

#########################################################案例3.日志分析
rdd = sc.textFile("C:/Users/小原/Desktop/日志数据.txt",1)

#1.高频时长
# rdd1 = rdd.map(lambda x:(x.split(" ")[0][0:2],1)).\
#            reduceByKey(lambda a,b : a+b).\
#            sortBy(lambda x : x[1],ascending=False,numPartitions=1).\
#            take(1)
# print(rdd1[0][0])

#2.搜索词top3
# rdd1 = rdd.map(lambda x:x.split(" ")).\
#     map(lambda x : (x[2],int(x[3])))
# # print(rdd1.collect())
# rdd2 = rdd1.reduceByKey(lambda a,b : a+b)
# # print(rdd2.collect())
# rdd3 = rdd2.sortBy(lambda x : x[1],ascending=False,numPartitions=1).\
#     map(lambda x : x[0])
# rdd4 = rdd3.take(3)
# print(rdd4)

#3.hadoop在哪个时段被搜索最多
# rdd1 = rdd.map(lambda x:(x.split(" ")[0][0:2],x.split(" ")[2])).\
#            filter(lambda x:x[1] == "hadoop").\
#            map(lambda x : (x[0],1)).\
#            reduceByKey(lambda a,b : a+b).\
#            sortBy(lambda x : x[1],ascending=False,numPartitions=1).\
#            take(1)
# print(rdd1)

#4.将文件转成json文件
# rdd1 = rdd.map(lambda x : x.split(" ")).\
#            map(lambda x :{"time":x[0],"id":x[1],"word":x[2],"pre":x[3]})
# rdd2 = rdd1.saveAsTextFile("D:/学校/日常数据/pyspark_output/pyspark_output4.json")







#
#
#
# sc.stop()
















# from pyspark.sql import SparkSession
#
# # 第一步
# spark = SparkSession.builder.master("local[2]").appName("test1").config(
#     "spark.sql.shuffle.partitions", 2).getOrCreate()
#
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


































