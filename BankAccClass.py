class BankAccount:
    interest_rate=10

    def __init__(self,withdraw_amt=0,deposit_amt=0,balance=0):
        self.balance=balance
        self.withdraw_amt=withdraw_amt
        self.deposit_amt=deposit_amt

    def deposit(self):
        self.balance=self.balance+self.deposit_amt
        print("deposited amount:",self.deposit_amt)
        print("current balance:",self.balance)
        

    def withdraw(self):
        if self.withdraw_amt>self.balance:
            print("Insufficient funds")
        else:
            self.balance=self.balance-self.withdraw_amt
            print("withdraw amount:",self.withdraw_amt)
            print("current balance:",self.balance)

    @classmethod
    def rate(cls):
        print("interest rate:",cls.interest_rate)
        cls.interest_rate=5
        print("changed interest rate",cls.interest_rate)

    @staticmethod
    def acc_number(acc_no):
        if acc_no.isdigit() and len(acc_no)>=6:
            print("Account number:",acc_no)
        else:
            print("Account number must be 6 digit")


obj=BankAccount(deposit_amt=1000,withdraw_amt=500)
obj.deposit()
obj.withdraw()
obj.rate()
obj.acc_number("123456")





