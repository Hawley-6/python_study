# # for循环:遍历输入字符串
#
# msg = input("请驶入需要遍历的字符串:")
#
# for s in msg:
#     print(f"元素:{s}")
# else:
#     print("遍历结束")

# 案例1:计算1-100之间奇数累加之和
# total = 0
# 原始版
# for i in range(1,101):
#     # print(i)
#     if i % 2 == 1:
#         total += i

# 简化版
# for i in range(1,101,2):
#     total += i

# print(f'1-100之间奇数累加之和: {total}')
# print("1-100之间奇数累加之和",total)

# 案例2:计算100-500之间所有3的倍数的数字之和
# total = 0
# for i in range(100,500):
#     if i % 3 ==0:
#         total += i
#
# print(f'100-500之间奇数累加之和: {total}')

# 嵌套循环:根据输入的长方形长度m,宽度n,打印一个长方形
# print()自带换行效果
# 1.接收键盘录入m,n
# m = int(input("输入长方形长度"))
# n = int(input("输入长方形宽度"))
# # 2.打印长方形
# for p in range(n): # 控制行
#     for i in range(m): # 控制列
#         print("*",end=" ")  # end 表示每次输出以什么结束,print 默认 end="\n"
#     print()

# 嵌套循环案例2:打印99乘法表
for i in range(1,10): # 外层循环控制行,第二个数
    for j in range(1,i+1): # 内层循环控制列,第一个数,被乘数
        print(f"{j}*{i}={i*j}",end="\t")
    print()