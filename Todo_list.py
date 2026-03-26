task = []
while True:
    a = int(input("请输入你想要的数字 1 添加任务 2 查看任务 3删除任务 4 退出 5 修改"))
    if a == 1:
        name=input("请输入任务")
        task.append({"name": name, "done":False})
        print(task)
    elif a == 2:
        print("当前任务")
        for i, t in enumerate(task, start=1):
            status ="✅"if t["done"] else "❌"
            print(f"{i}.{t}.{status}")

    elif a==3:
        for i, t in enumerate(task, start=1):
            print(f"{i}.{t}")
        print("输入你要删除的任务编号")
        num=int(input())
        if 1<= num <= len(task):
            task.pop(num-1)
        print(f"{num}.已经删除")

    elif a == 5:
        num = int(input("输入你要修改的数字"))
        task[num-1]["done"]=True
        print(task)

    elif a == 6:
        print("保存文件夹")
        with open("任务.txt","w",encoding="utf-8")as f:
            f.write(str(task))
            f.close

    else:
        print("退出程序")
        break
