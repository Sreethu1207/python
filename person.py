class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display_info(self):
        print("name:",self.name,"age:",self.age)

class student(person):
    def __init__(self,mark,name,age):
        self.mark=mark
        super().__init__(name, age)

    def calculate_avg(self):
        return  sum(self.mark)/len(self.mark)

    def display_result(self):
        print("average:",self.calculate_avg())


obj=student([34,35,36],"sreethu",23)
obj.display_info()
obj.calculate_avg()
obj.display_result()






