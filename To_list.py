import json
class Task:
    def __init__(self,name):
        self.name = name
        self.done = False

    def to_task(self):
        return{ "name" : self.name,
                 "done" : self.done}



class TodoList:
    def __init__(self,name="默认清单"):
        self.records=[]
        self.name= name

    def add_task(self):

        task = input("请输入任务")
        self.records.append(Task(task))
        print(f"已添加了任务{task}")

    def delete_task(self):
        num = int(input("请输入要删除的序号"))
        index = num-1
        if 0 <= index < len(self.records):
            self.records.pop(index)

        else:
            print("该序号不存在")



    def show_task(self):
        print(f"当前清单{self.name}")
        if  self.records:
         for i,t in enumerate(self.records,start=1):
                if t.done :
                   status="已完成"
                else:
                    status = "未完成"

                print(f"{i}.{self.name}.任务是：{t.name},状态是：[{status}]")

        else:
            print("列表为空")

    def comple_task(self):
        num = int(input("请输入要修改的序列号"))
        index = num-1
        if 0 <= index < len(self.records):
            #列表只能通过索引去找，然后加要改的键，后面是要改成什么值
            self.records[index].done = True
            print(self.records)
        else:
            print("输入的序号不存在")


    def save_task(self):
        with open (f"{self.name}_task.json","w",encoding="utf-8") as f:

            json.dump([task.to_task()for task in self.records], f,ensure_ascii=False)
            print("保存成功")

    def load_task(self):
        try:
            self.records=[]
            with open (f"{self.name}_task.json","r",encoding="utf-8") as f:
                tasks=json.load(f)
                for task in tasks:
                    t = Task(task["name"])
                    t.done = task["done"]
                    self.records.append(t)
                print("任务导出成功")
        except json.JSONDecodeError:
            print(f"没找到{self.name}的文件")

    def out_task(self):
        print("退出是否要保存，是为Y，不是为N")
        out = str(input("请输入你的选择"))
        if out=="Y":
            self.save_task()
        else:
            pass

    def new_name_task(self):
        print("执行修改任务操作")
        num =int(input("请输入你要的修改的序号"))
        index = num - 1
        if 0 <= index < len(self.records):

            new_name = input("请输入你想修改后的名字")
            self.records[index].name = new_name
            print(f"修改了第{num}任务名字为{new_name}")
        else:
            print("输入的序号错误")


def switch_todolist(todo1,todo2):
    print("1. 选择工作清单")
    print("2. 选择生活清单")
    print("3. 退出")
    choice = int(input("请输入你要选择的数字"))
    if choice == 1:
        return todo1
    elif choice == 2:
        return todo2
   
    else:
        print("输入错误，请重新输入")
        return switch_todolist(todo1,todo2)

def main():
    todo1 = TodoList("工作")
    todo2 = TodoList("生活")

    while True:
        current= switch_todolist(todo1,todo2)
        if current is None:
            break
        current.load_task()




        while True:

            print("1 添加任务")
            print("2 删除任务")
            print("3 查看任务")
            print("4 标记完成")
            print("5 保存")
            print("6 退出")
            print("7 修改任务名称")
            a =int(input("请输入数字"))

            if a == 1:
                current.add_task()

            elif a==2:
                current.delete_task()

            elif a==3:
                current.show_task()
            elif a==4:
                current.comple_task()
            elif a==5:
                current.save_task()
            elif a==6:
                current.out_task()
                break
            elif a==7:
                current.new_name_task()
            else:
                print("输入错误，重新输入")


if __name__ == "__main__":
    main()