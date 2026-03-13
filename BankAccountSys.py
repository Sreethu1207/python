class Account():
    def __init__(self, name, branch, balance):
        self.name = name
        self._branch = branch
        self.__balance = balance

    def deposit(self, amount):
        self.__balance = amount + self.__balance
        print(self.__balance)

    def withdraw(self, amount):
        self.__balance = self.__balance - amount
        print(self.__balance)


class savingsAccount(Account):
    def details(self):
        print(self.name, self._branch)


obj=savingsAccount("sreethu",12345,5000)
obj.deposit(1000)
obj.withdraw(500)
obj.details()
print(obj.name)



