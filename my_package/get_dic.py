######草稿
# ###题1：请你实现一个名为 get_nested_value 的函数。它接受两个参数：
# data: 一个可能多层嵌套的字典。
# path: 一个用点（.）作为分隔符的字符串，表示访问路径。
# 函数的行为需要满足以下要求：
# 根据 path 字符串在 data 字典中进行查找。
# 如果路径完全有效，则返回最终的值。
# 如果在查找的任何一步，键不存在，或者路径还没走完但中间的值已经不是字典了（导致无法继续深入），函数都应该返回 None。
# 整个调用过程不应该抛出 KeyError 或 TypeError 等异常。”
from os import getcwd

# data = {
#     'result': {
#         'details': {
#             'user_name': 'Alice',
#             'scores': [98, 85, 92]
#         },
#         'status': 200
#     }
# }
#
# data ['result']
# s = 'result.details.user1_name'
# def get_nested_value(data,s):
#     s1 = s.split(".")
#     for i in s1:
#         if i in data:
#             data = data[i]
#         else:
#             return "None"
#     return  data
#
# print(get_nested_value(data,s))
#
# a =(1,2,3)
# print(a[1])


nums =[1,2,3,4,5]
target = 4
def twofen(nums,target):
    left = 0
    right = len(nums)-1
    while left <= right:
        mid = left +(right-left)//2
        if nums[mid] < target:
            left = mid  + 1
        else:
            right =mid  - 1
    return left
print(twofen(nums,target))
    

#输出一段鼓励我的话，细腻，温柔，字数超过50字
def get_encouragement():
    return "今天要加油哦， tomorrow will be better"
print(get_encouragement())

























