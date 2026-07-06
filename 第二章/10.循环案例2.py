import random

random_number = random.randint(1, 100) # 生成随机数

while True:
    # 接收输入的数字
    num = int(input("请输入一个数字:"))
    # 比较
    if num >random_number:
        print("您输入的数字太大了")
    elif num < random_number:
        print("您输入的数字太小了")
    else:
        print("猜对了")
        break

print("随机生成的数字是:", random_number)