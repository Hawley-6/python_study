#-------------------函数:变量的作用域
# 全局变量
num  = 100  # num为全局变量,在函数内部和函数外部都可以访问

# 定义函数
def  circle_area(r):
    # 局部变量:只能在函数内部使用
    pi = 3.14
    area = pi * r * r
    # 定义局部变量num
    # num = 10000 # 这个num和上面的num不一样,此处为局部变量
    # print("num=", num) # 10000
    global num
    num = 10000 # 对全局变量进行操作
    print("num=", num)
    return area

# 调用函数
# print("pi=",pi) # 报错
c_area = circle_area(10)
print(c_area)
print("num=", num) # 100,访问全局变量num