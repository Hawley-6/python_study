# 字典--key不能重复(如果重复,后面的值会覆盖前面的值), key必须是不可变类型(str,int,float,tuple)像dict,list,set是可变类型
# 定义字典
dict1 = {"王林":670, "李慕婉":608, "徐立国":580, "韩立":688}
# dict1 = {"王林":670, "李木碗":608, "徐立国":580, "韩立":688,"王林":700} # 此时后面的王林对应的700会覆盖掉前面的670
print(dict1)
print(type(dict1))
dict_k = {}
print(dict_k)

#  key必须是不可变类型(str,int,float,tuple)像dict,list,set是可变类,则不行
dict2 = {0:670, 1:608, 2:580, 3:688}
dict3 = {0:670, 1.5:608, (1,2):580, "韩立":688}
# dict3 = {0:670, 1.5:608, (1,2):580, ['A','B']:688} # 不行

# 访问--根据key找value
print(dict1["李慕婉"])
dict1["李慕婉"] = 688 #修改字典的值value,但是key是不可修改的
print(dict1["李慕婉"]) # 字典的值是可以被修改的

# --------------字典常见操作-------------
dict1 = {"王林":670, "李慕婉":608, "徐立国":580, "韩立":688}
print(dict1)


# 添加 - key不存在就是添加
dict1["涛哥"] = 680
print(dict1)

# 修改 - key存在就是修改
dict1["涛哥"] = 620
print(dict1)

# 查询
print(dict1["涛哥"]) # 根据key获取value
print(dict1.get("涛哥")) # 根据key获取value

print(dict1.keys()) # 获取所有key
print(dict1.values()) # 获取所有value
print(dict1.items()) # 获取所有键值对 key:value

# 删除
score = dict1.pop("徐立国")
print(score)
print(dict1)

del dict1["韩立"]
print(dict1)

# 遍历
for k in dict1.keys():
    print(f"{k}:{dict1[k]}")
# 方法二
for item in dict1.items(): # item得到的是一个元组,dict1.items()得到所有的键值对,每个键值对存储在一个元组中
    print(f"{item[0]}:{item[1]}")

# 方法三,解包操作,相当于对方法二中的元组item解包,item[0]对应于k,item[1]对应于v
for k, v in dict1.items():
    print(f"{k}:{v}")

#----案例---
# 开发一个购物车管理系统,实现商品信息的添加,修改,删除,查询功能.系统使用字典结构存储商品数据
# 1. 添加购物车:用户根据提示录入商品名称,以及该商品的价格,数量,输入完成后修改该商品信息
# 2. 修改购物车: 要求用户输入要修改的购物车商品名称,然后再提示输入该商品的价格,数量,输入完成后修改该商品信息
# 3. 删除购物车:要求用户输入要删除的购物车名称,根据名称删除购物车的商品
# 4. 查询购物车: 将购物车中的商品信息展示出来,格式为:"商品名称:xxx,商品价格:xx,商品数量:xx"
# 5. 退出购物车
# 结构: shopping_cart = {"Meta80": {"Price": 6999, "num":2},"鼠标":{...}} #商品的名称作为key,其值又是一个字典,子字典中有两个key,对应价格和数量

shopping_cart = {}
menu = """
#########购物车系统########
#      1. 添加购物车     #
#      2. 修改购物车     #
#      3. 删除购物车     #
#      4. 查询购物车     # 
#      5. 退出购物车     #
#########################
"""

# 控制台输出--制作菜单
print("欢迎使用购物车管理系统")
while True:
    print(menu)

    i = input("请选择要执行的操作(1-5):")
    match i:
        case "1": # 添加购物车
            goods_name = input("请输入商品名称:")
            goods_price = float(input("请输入商品价格:"))
            goods_num = int(input("请输入商品数量:"))

            # 如果商品存在,则不执行添加,提示信息
            if goods_name in shopping_cart:
                print("该商品已存在,请重新选择")
            else:
                shopping_cart[goods_name] = {"price": goods_price, "num": goods_num}
                print(f"商品添加完毕")
        case "2": #  修改
            goods_name = input("请输入要修改商品名称:")

            if goods_name not in shopping_cart:
                print("商品不存在,重新选择")
            else:
                goods_price = float(input("请输入商品最新的价格:"))
                goods_num = int(input("请输入商品最新的数量:"))
                shopping_cart[goods_name] = {"price": goods_price, "num": goods_num}
                print("修改完毕")
        case "3": # 删除
            goods_name = input("请输入要删除商品名称:")
            if goods_name not in shopping_cart:
                print("商品不存在,重新选择")
            else:
                del shopping_cart[goods_name]
                print("删除完毕")
        case "4": # 查询
            for goods_name in shopping_cart.keys():
                goods_info = shopping_cart[goods_name]
                print(f"{goods_name},价格{goods_info["price"]},数量{goods_info["num"]}")
                # price, num = shopping_cart[goods_name]
                # print(f"{goods_name},价格{price},数量{num}")
        case "5": # 退出
            print("退出")
            break
        case _:
            print("非法操作,不支持")
    #  执行的具体操作

