import json

class Task:
     def __init__(self,name):
         self.name = name
         self.done = False

    def to_list(self):
        return{
            "name": self.name,
            "done": self.done
        }
    


class Tasklist:
    def __init__(self,name = "默认清单"):
        self.name = name























            print("1 添加任务")
            print("2 删除任务")
            print("3 查看任务")
            print("4 标记完成")
            print("5 保存")
            print("6 退出")
            print("7 修改任务名称")
            a =int(input("请输入数字"))