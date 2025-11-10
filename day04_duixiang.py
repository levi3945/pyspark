# # 设计类 设计表格
class Person:
    name = None
    gender =  None
    age = None
    def info(self,msg):
        print(f"hi,i am ,{msg}")

Person().info("hello")

# # 设计对象 打印表格
# p1 = Person()
# # 给对象赋值 填写表格
# p1.name = "zkw"
# p1.gender = "female"
# p1.age = 17
# # 打印对象
# p1.info("hello")

# class clock:
#     id = None
#     price = None
#
#     def __init__(self,id,price):
#         self.id = id
#         self.price = price
#     def work(self):
#         import winsound
#         winsound.Beep(1000,500)
#
# clock("4","400")
# print(p4.id)


#
# clock1 = clock()
# clock1.id = "1"
# clock1.price = "100"
# clock2 = clock()
# clock2.id = "2"
# clock2.price = "200"
# clock1.work()

# class student:
#     def __init__(self,name):
#         self.name = name
#
# for i in range(2):
#     print(f"请输入第{i+1}个学生的信息：")
#     name = input("请输入学生姓名：")
#     s = student(name)
#
# print(s.name)

# class phone :
#     name = None
#     __v = 1
#     def eng(self,data:list):
#         data.append("单核")
#         print("以单核运行")
# class bbj:
#     name1 = 'bbj'
#     price2 = 1500
#
#
# class phone1(phone,bbj):
# #     pass
# #
# # # p1 = phone1()
# # # print(p1.name1)
# # p1.eng(["双核"])
# data = [1,2,3,4,5]
# from typing import Union
# def test(data:Union[list,int]) ->str:
#     print( data)
#     return str(data)
# test()
#
#
# from typing import Union
# dict1:dict[int,Union[str,int]] = {1:'100',2:100}
#小写

