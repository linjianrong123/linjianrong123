import json
try:
    with open("castSystem.txt","r",encoding="utf-8") as t:
        records=json.load(t)
except:
        records=[]

while True:
    try:
        a=int(input("请输入数字1是收入2是支出3是查看4查看余额"))
        if a == 1:
            money=int(input("请输入金额"))
            note = input("请输入备注")
            category=input("请输入类别")
            records.append({
                "type": "收入",
                "money": money,
                "note": note,
                "category":category
            })
            print(records)

        elif a == 2:
            money = int(input("请输入支出的金额"))
            note = input("请输入备注")
            category = input("请输入类别")
            records.append({
                "type":"支出",
                "money": money,
                "note":note,
                "category": category
            })
            print(records)

        elif a == 3:
            for i,r in enumerate(records,start=1):

                print(f"第{i}个的类型{r['type']}，{r['money']}，备注是{r['note']}")
        elif a == 4:
            balance = 0
            for r in records:

                if r["type"] == "收入":
                    balance +=r["money"]
                if r["type"] == "支出":
                    balance -=r["money"]
            print(balance)

        elif a == 5:
            income=0
            expence=0
            for i in records:
                if i["type"] =="收入":
                    income += i["money"]
                   
                elif i["type"] =="支出":
                    expence += i["money"]
            print (expence)
            print(income)
            print(f"余额为[{income - expence}]")

        elif a== 6:
            stats= {}
            for i in records:
                cat =i["category"]
                if cat not in stats:
                    stats[cat]= 0
                if i["type"] == "收入":
                     stats[cat] += i["money"]
                else:
                    stats[cat] -= i["money"]
            for k, v in stats.items():
                print(f"{k}：{v}")

        elif a==7:
            with open ("castSystem.txt","w",encoding="utf-8") as f:
                json.dump(records,f)
                f.close()
                print("保存成功并退出")
            break

    except Exception as e:
        print({e})