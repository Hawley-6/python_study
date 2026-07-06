# 函数定义
# 注意:函数定义的时候并不会执行,只有在调用函数的时候,函数体的逻辑才会执行;函数必须先定义后调用
# def out_line():
#     print("----------------")
#     print("----------------")
#
# # 函数调用
# out_line()

# 函数的参数与返回值
# 函数1: 计算圆的面积--半径
# def circle_area(r):
#     area = 3.14 * r **2
#     return area
#
# area = circle_area(10)
# print(area)

# 函数2: 计算长方形的面积
# def rectangle_area(a,b):
#     """
#     该函数用于根据长方形长度和宽度计算长方形面积
#     :param a: 长度
#     :param b: 宽度
#     :return: 长方形的面积
#     """
#     area = a * b
#     return area
# print(rectangle_area(10,20))
# # help(rectangle_area)

# 函数3: 计算圆的面积和周长(多个返回值--->多个返回值之间逗号分隔,且返回的多个返回值会封装到元组类型之中-->()定义
# def circle_area_len(r):
#     """
#     根据圆的半径,计算圆的面积和周长
#     :param r: 半径
#     :return: 圆的面积,圆的周长
#     """
#     # area = 3.14 * r **2
#     # len = 2 * 3.14 * r
#     return 3.14 * r **2, round(2 * 3.14 * r,1)

# round(a,b)函数是python内置函数,用于将小数a四舍五入到b规定的小数点位数
# al = circle_area_len(10)
# print(al)
# print(type(al))
#
# area, len = circle_area_len(10) # 解包操作
# print(area)
# print(type(area))

def function_a():
    print("a...before")
    function_b()
    print("a...after")

def function_b():
    print("b...before")
    function_c()
    print("b...after")

def function_c():
    print("c...")

function_a()
print("函数调用完毕")