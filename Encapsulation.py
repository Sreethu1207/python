class employee:
    def __init__(self, name, salary):
        self.name = name
        # self._salary = salary  # protected variable  used only inside the subclass ,it is a warning for developers
        self.__salary = salary   # private variable 

    def dispaly(self):
        print("display data")

    def get_data(self):      # getter method:get data
        return self.__salary

    def set_data(self):    # setter method:set data
        self.__salary=2000


obj = employee("Sreethu", 1000)
obj.dispaly()
# print(obj.__salary)  # public_variable:implementation levels
print(obj.get_data())
obj.set_data()
print(obj.get_data())

