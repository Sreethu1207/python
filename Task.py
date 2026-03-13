class taskmanage:
    def __init__(self):
        self.tasks=[]

    def add(self):
        task =input("enter the task:")
        self.tasks.append(task)
        self.listtask()

    def remove(self):
        position=int(input("enter the position"))
        self.tasks.pop(position-1)
        self.listtask()

    def listtask(self):
        print(self.tasks)

    def choices(self):
        while True:
            choice=input("1.add task\n2.remove task\n3.list of task\n4.exit\nenter the choice:")
            if choice=='1':
                self.add()
            elif choice=='2':
                self.remove()
            elif choice=='3':
                self.listtask()
            elif choice=='4':
                break
            else:
                print("invalid choice")

obj=taskmanage()
obj.choices()












