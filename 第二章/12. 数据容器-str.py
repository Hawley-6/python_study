# 字符串基本操作-->不可变性(无法修改),有序性,可迭代性
# s = "Hello-python"
#
# print(s[4]) # 正向索引
# print(s[-8]) # 反向索引
#
# # 字符串不可修改
# # s[4] = "X" # 报错
# # print(s)
#
# # 遍历输出
# for i in s:
#     print(i)
#
# # 包含开始位置,不包含结束位置
# print(s[0:5:1])
# print(s[:5:1])
# print(s[:5:])
# print(s[:5])
#
# print(s[0:-1])
# print(s[6:12:])
#
# print("------------------------------------------")
# # 步长-->正数:从前往后截取;负数:从后往前截取
# print(s[0:5:2])
# print(s[0:5:-1]) # 0:5 指定了开始和结束的位置,相当于已经指定了从前往后;而-1又是指定从后往前,二者冲突
# print(s[-1:-7:-1])
# print(s[::-1]) # 整个字符串反转

# s = "Hello-Python-Hello-World"
#
# # find() 查找指定字符串第一次出现的索引位置
# index = s.find("-")
# print(index)
#
# # count() 统计子字符串在所制定字符串中出现的次数
# c = s.count("o")
# print(c)
#
# # upper() 转为大写
# su = s.upper()
# print(su)
#
# # lower() 转为小写
# sl = s.lower()
# print(sl)
#
# # split() 将字符串按照制定字符串切割为列表
# slist = s.split("-")
# print(slist)
#
# # strip() 去除字符串两端的空格
# ss = s.strip()
# print(ss)
#
# # replace()将字符串中指定子串替换为新的内容
# sr = s.replace("-", "_")
# print(sr)
#
# # startwith()/endwith() 判断字符串是否以制定的字符串开头/结尾,返回布尔值
# A = s.startswith("Hello")
# print(s.startswith("Hello"))
# print(s.endswith("Python"))


# ---字符串案例--
# 案例1:邮箱格式验证:用户输入一个邮箱,验证邮箱格式是否正确(包含一个@和至少一个.,如果输入正确,输出"邮箱格式正确",否则输出"邮箱格式错误")
# 方式1
# # 1. 接受用户输入邮箱
# mail = input("请输入邮箱:")
#
# # 2. 判断邮箱的格式
# if mail.count("@")==1 and mail.count(".")>=1:
#     print(f"{mail}是合法的邮箱")
# else:
#     print(f"{mail}是非法的邮箱")

# 方式2: in 运算符 --->判断子字符串是否存在字符串中,存在返回True,不存在返回False
mail = input("请输入邮箱:")

# 2. 判断邮箱的格式
if mail.count("@")==1 and "." in mail:
    print(f"{mail}是合法的邮箱")
else:
    print(f"{mail}是非法的邮箱")