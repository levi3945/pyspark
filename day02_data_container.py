#列表
from asyncore import read

list1 = [4,1,2,3,4,5,6,7,8,9,10]

#元组
tuple1 = (1,2,3,4,5,6,7,8,9,10)

#字符串
str1 = "hi kk"

#集合
set1 = {4,1,2,3,4,5,6,7,8,9,10}

# 字典
dict1 = {
    "kk":{"a":99,"b":100,"c":1},
    "zz":{"a":88,"b":99,"c":1}
}

print(len(list1),min(tuple1),len(str1),len(set1),len(dict1))
print(max(list1),min(tuple1),max(str1),max(set1),max(dict1))

str(list1)
print(str(list1))
print(tuple(list1))

sorted(list1)
print(sorted(list1,reverse=True))

str1 = "aAsA"
str2 = "acca"
print(max(str1))
print(max(str1,str2))
print(min(str1))

if "aaa" > "aac":
    print(1)
else:
    print(0 )
print("aa" > "ab")

x,y,z = 1,2,"hi"
print(x,y,z)

def ss(a,b,c = "sssr"):
    print(a,b,c)
ss(3,b=2)

def name(**kwargs):
    print(kwargs)
name(a=1,b=2,c=3)

print("-----------------------------------------")
def test(a):
    result = a(1,2)
    print(type( result))
    print(result)

def co(a,b):
    re = a+b
    return re
print(test(co))
print(lambda a,b:a+b)

def tt(a):
    print(a(1,2))

tt(lambda a,b:a**b )

open(r"C:\Users\小原\Desktop\aabb.txt","r",encoding="utf-8")
