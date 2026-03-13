class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance

    def deposit(self,amount):
        print("deposit amount:",amount)
        amount=amount+self.balance
        print("current balance",amount)

    def withdraw(self,amount):
        print("withdraw amount:",amount)
        if self.balance<amount:
            print("Insufficient funds")
        else:
            self.balance=self.balance-amount
            print("current balance",self.balance)


obj=BankAccount("Sreethu",2000)
obj.deposit(1000)
obj.withdraw(800)







