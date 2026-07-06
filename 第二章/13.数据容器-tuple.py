# # 元组基本操作-tuple
# # 定义
# t1 = (80, 95, 78, 50, 76, 80, 85, 20)
#
# print(t1)
# print(type(t1))
#
# # 索引访问
# print(t1[0])
# print(t1[-1])
#
# # t1[0] = 100 # 元组的三个特点:可重复,有序,不可修改
#
# # 切片操作
# print(t1[0:5:1])
#
# # count() 统计元素个数
# print(t1.count(80))
#
# # index() 获取元素的索引(第一个元素的位置)
#
# # 注意点:如果定义单元素的元组,单个元素之后需要加上都好,比如(100,)
# t2 = ()
# print(t2)
# print(type(t2)) #输出的类型是tuple
#
# t3=(100) # 这与直接定义t3=100效果一样,()作用:定义元组;将表达式括起来
# print(type(t3)) # 类型是int
#
# t4=(100,)
# print(type(t4)) # 类型tuple

#--------元组tuple组包与解包-------
# 组包:将多个元素合并到一个容器(元组,列表)中
t1 = (5, 7, 9, 10, 2, 23, 12)
t2 = 5, 7, 9, 10, 2, 23, 12
print(t1)
print(t2) # 两个效果一样的,不加括号定义的也是元组,但一般习惯加()

# 解包:将容器解开为一个个独立的元素赋值给多个变量
# 基础解包操作: t1中有多少个元素前面就定义多少个变量
# 基础解包: 保证变量数量与容器的个数一样
a, b, c, d, e, f, g = t1
print(a, b, c, d, e, f, g)

# *扩展解包(* 收集剩余的所有元素, 封装到一个列表list中)
first, second, *other, last = t1 # 解包的时候*需要最后考虑,先将第一个元素赋值给first,第二个元素赋值给second,最后一个元素赋值给last
print(first, second, last)
print(other) #封装到列表中

*other, last2, last1 = t1
print(last1)
print(last2)

# 案例1: 现有2个变量,分别为:a=100, b = 20,现需要将这两个变量值交换,然后输出到控制台
a = 100
b = 20
# t = (a, b)
# b, a = t
# 组包: t = b, a
# 解包: a, b = t
a, b = b, a
print(a, b)


# 案例2: 现有3个变量, 分别为: a = 100, b = 200, c = 300, 现需要将这三个变量值进行交换,将a,b,c值分别赋值给c,a,b,输出
a = 100
b = 200
c = 300
# tt =(a, b, c)
# c, a, b = tt
c, a, b = a, b, c
print(a, b, c)


# 案例:根据提供的学生成绩单,完成如下需求:
# 计算每个学生的总分,各科平均分,然后一并输出;
# 统计各科成绩的最低分\最高分\平均分,并输出
# 查找成绩优秀(均分大于90)的学生,并输出

# 元组中嵌套一个元组
students = (
    ("S001", "王林", 85, 92, 78),
    ("S002", "李慕婉", 92, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周轶", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "遁天", 66, 59, 72),
)

# 计算每个学生的总分,各科平均分,然后一并输出;--->{avg:.1f}--->指定输出的格式,保留一位小数,f-float
print("学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t总分\t\t平均分")
# 方式一:
# for s in students:
#     total = s[2] + s[3] +s[4]  # 总分
#     avg = total / 3 # 平均分
#     print(f"{s[0]} \t {s[1]} \t {s[2]} \t {s[3]} \t {s[4]} \t {total} \t {avg:.1f}")
# 方式二: 借助元组的解包实现
for id,name,chinese,math,english in students:
    total = chinese + math +english  # 总分
    avg = total / 3 # 平均分
    print(f"{id} \t {name} \t {chinese} \t {math} \t {english} \t {total} \t {avg:.1f}")

print()
# 统计各科成绩的最低分\最高分\平均分,并输出
# 获取各科的成绩列表
chinese_scores = [s[2] for s in students] #列表推导式
math_scores = [s[3] for s in students]
english_scores = [s[4] for s in students]
print(f"语文最低分{min(chinese_scores)}, 最高分{max(chinese_scores)}, 平均分{sum(chinese_scores)/len(chinese_scores)}")
print(f"数学{min(math_scores)}, 最高分{max(math_scores)}, 平均分{sum(math_scores)/len(math_scores)}")
print(f"语文最低分{min(english_scores)}, 最高分{max(english_scores)}, 平均分{sum(english_scores)/len(english_scores)}")
print()

# 查找成绩优秀(均分大于90)的学生,并输出
# 方式一
print("优秀学生(平均分大于90)名单如下")
for s in students:
    total = s[2] + s[3] + s[4]  # 总分
    avg = total / 3  # 平均分
    if avg > 90:
        print(f"学号{s[0]},姓名{s[1]},平均分{avg:.1f}")

# 方式二: 基于元组解包的形式
for id,name,chinese,math,english in students:
    total = chinese + math + english  # 总分
    avg = total / 3  # 平均分
    if avg > 90:
        print(f"学号{id},姓名{name},平均分{avg:.1f}")