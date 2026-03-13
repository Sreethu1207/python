from abc import ABC,abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self):
        pass


class CreditCardPayment(payment):
    def pay(self,amount,payment_method):
        print("paid",amount,"using credit card")


class upi(payment):
    def pay(self,amount,payment_method):
        print("paid", amount, "using upi")

class PayPal(payment):
    def pay(self,amount,payment_method):
        print("paid", amount, "using Paypal")


class COD(payment):
    def pay(self,amount,payment_method):
        print("paid", amount, "using COD")

obj1=COD()
obj1.pay(1000,"COD")
obj2=PayPal()
obj2.pay(1000,"PayPal")
obj3=upi()
obj3.pay(1000,"UPI")
obj4=CreditCardPayment()
obj4.pay(1000,"Creditcard payment")



