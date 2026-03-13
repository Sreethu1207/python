class parrot:
    def fly(self):
        print("parrot can fly")

    def swim(self):
        print("parrot can't swim")

class penguin:
    def fly(self):
        print("penguin can't fly")

    def swim(self):
        print("penguin can swim")


def test(bird):          # method overloading
    bird.fly()
    bird.swim()


obj=parrot()
test(obj)
obj2=penguin()
test(obj2)