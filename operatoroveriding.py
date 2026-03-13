# operator overloading:allows the same operator to have different meanings depending on the context
class product:
    def __init__(self,name,price):
        self.name=name
        self.price=price

    def __add__(self, other):
        return self.price+other.price


bread=product("bread",30)
milk=product("milk",40)
print(bread+milk)

