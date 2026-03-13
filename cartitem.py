class cartItem:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity

    def __add__(self, other):
        return self.price*self.quantity+other.price*other.quantity

    def __mul__(self):
        return self.price*self.quantity

    def __str__(self):
        return f"{self.name}:{self.price*self.quantity}"


bread=cartItem("bread",25,2)
pen=cartItem("pen",10,3)
# print(bread+pen)
# print(bread.price*bread.quantity)
print(bread)
print(pen)


