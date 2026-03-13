class Employee:
    def __init__(self,salary=10000):
        self.salary=salary
        print("salary:",self.salary)

    def excellent(self):
        bonus=2000
        ex_sal=self.salary+bonus
        print("salary+bonus:",ex_sal)

    def verygood(self):
        bonus=1000
        v_sal=self.salary+bonus
        print("salary+bonus:",v_sal)

    def good(self):
        bonus=500
        g_sal=self.salary+bonus
        print("salary+bonus:",g_sal)

    def average(self):
        print(self.salary)

    def choice(self):

        while True:
            rating=input("1.excellent\n2.very good\n3.good\n4.average\n5.exit\nenter the performance:")
            if rating=='excellent':
                self.excellent()
            elif rating=='verygood':
                self.verygood()
            elif rating=='good':
                self.good()
            elif rating=='average':
                self.average()
            elif rating=='exit':
                break
            else:
                print('invalid choice')



obj=Employee()
obj.choice()



