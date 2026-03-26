import random
f= 0
d =0
while True:

    a = random.choice(["石头","布","剪刀"])
    print(a)
#电脑随机
# 用户输入

    b = input("请输入你要出的招数")
    if a==b:
        print("平局")
    elif ((a =="石头" and b =="布")or
        (a =="布" and b=="剪刀")or
        (a == "剪刀" and b =="石头")):
        print("你赢了")
        f=0
        f += 1
    else:
        print ("你输了")
        d += 1
    print(f"电脑已经赢了{d}次，你已经赢了{f}次")
    c =input("是否再玩一次")
    if c == "Y":
        continue
    else:
        break
