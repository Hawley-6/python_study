# #定义列表
# s = [56, 90, 88, 65, 990, "A", "hello", True]
#
# print(type(s))
#
# # 访问列表元素
# # 获取
# print(s[2])
# print(s[-6])
#
# print(s[0])
# print(s[-8])
# # 修改
# s[5] = "ABC"
# print(s)
#
# # 注意:如果制定的索引超出范围,会报错
# # s[10] = "DEF"
# # print(s)
#
# # 删除
# del s[6]
# print(s)
#
# # 遍历
# for item in s:
#     print(item)
#
# # 列表切片
# # 定义列表
# s = ["A", "C", "H", "K", "L", "B","D", "X", "C", "U"]
#
# # 切片操作
# print(s[0:5:1])
# print(type(s[0:5:1]))
#
# # 第一个冒号不能省略
# print(s[:5:1])
# print(s[:5:])
# print(s[:5])
#
# print(s[0:5:2])
# print(s[0:-2:1])
#
# print(s[0:])
#
# s = [56, 90, 88, 65, 90, 100, 209, 72, 145, 188]
# s.append(188)
# print(s)
#
# s.insert(2, 80)
# print(s)
#
# s.remove(90)
# print(s)
#
# e = s.pop(1)
# print(e)
#
# e2 = s.pop()
# print(e2)
# print(s)
#
# s.sort()
# print(s)
#
# s.reverse()
# print(s)
#
#
# # 案例1. 将用户输入的10个数字,存储到一个列表中,并将列表中的数字进行排序,输出其中最小值最大值平均值
# # 1.定义列表
# num_list = []
#
# # 2. 将用户输入的10个数字存入列表
# for i in range(10):
#     num = int(input("输入一个有效的数据"))
#     num_list.append(num)
#
# print("数字列表:",num_list)
# # 3. 排序
# num_list.sort()
# print("排序后数字列表:",num_list)
# # 4. 输出其最小值最大值和平均值-->sum() 求和,len() 获取列表元素个数/长度
# print("最小值:",num_list[0])
# print("最大值:",num_list[-1])
# print("平均值:",sum(num_list)/len(num_list))

# # 案例2: 合并两个列表的元素,并对合并的结构进行去重复处理
# num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
# num_list2 = [5, 80, 72, 35, 60, 123, 54, 29, 91]
#
# # 1. 合并列表
# for num in num_list2:
#     num_list1.append(num)
#
# print("合并后的原始列表", num_list1)
#
# # 2. 去重复记录
# new_lis = [] # 去除重复记录后的列表
# for num in num_list1:
#     # 判断new_list是否存在num元素,如果不存在,再添加
#     if num not in new_lis:  # in-判断元素是否new_list1中,如果存在返回Ture; 不存在返回False
#         # 三个逻辑运算符 and or not
#         new_lis.append(num)
# print("去除重复元素之后的列表:", new_lis)

# 案例2: 合并两个列表的元素,并对合并的结构进行去重复处理-简化版(基于解包进行合并)
# num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
# num_list2 = [5, 80, 72, 35, 60, 123, 54, 29, 91]
#
# # 1. 合并列表
# # 解包操作: 将列表这一类容器解开成一个一个独立的元素
# # 组包: 将多个值合并到一个容器
# num_list = [*num_list1, *num_list2]
#
# print("合并后的原始列表", num_list)
#
# # 2. 去重复记录
# new_lis = [] # 去除重复记录后的列表
# for num in num_list:
#     # 判断new_list是否存在num元素,如果不存在,再添加
#     if num not in new_lis:  # in-判断元素是否new_list1中,如果存在返回Ture; 不存在返回False
#         # 三个逻辑运算符 and or not
#         new_lis.append(num)
# print("去除重复元素之后的列表:", new_lis)

# 案例2: 合并两个列表的元素,并对合并的结构进行去重复处理-简化plus版
# num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
# num_list2 = [5, 80, 72, 35, 60, 123, 54, 29, 91]
#
# # 1. 合并列表
# # +
# num_list = num_list1 + num_list2
#
# print("合并后的原始列表", num_list)
#
# # 2. 去重复记录
# new_lis = [] # 去除重复记录后的列表
# for num in num_list:
#     # 判断new_list是否存在num元素,如果不存在,再添加
#     if num not in new_lis:  # in-判断元素是否new_list1中,如果存在返回Ture; 不存在返回False
#         # 三个逻辑运算符 and or not
#         new_lis.append(num)
# print("去除重复元素之后的列表:", new_lis)

# 案例3: 生成1-20之间的平方列表(传统方式)
num_list = []
for num in range(1, 21):  #range 含头不含尾
    num_list.append(num**2)
    # 平方:**2
print(num_list)

# 案例3-方式2:列表推导式(按一定的规则快速生成一个列表的方法-->语法格式:[要插入的值的表达式 for i in 序列/列表])
num_list2 = [i**2 for i in range(1,21)]
print(num_list2)

# 案例4-从一个数字列表中提取所有偶数,计算其平方,组成一个新列表
# 看到是由一个列表组成新的列表,想到用列表推导式
# 列表推导式语法格式2: [要插入的值的表达式 for i in 序列/列表 if 条件]
num_list = [12, 32, 45, 77, 80, 33, 57, 97, 98, 110, 111, 122]
new_list = [i**2 for i in num_list if i % 2 ==0]

print(new_list)