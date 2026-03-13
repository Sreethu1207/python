class product:                            # variable implementation of properties
    name="Futura"
    print(name)


class name:                       # methods:methods are functions inside a class  implementation of behaviour(functions)
    def demo(self,a,b):                     # self: reference to the current object
        print(a+b)

    def data(self):
        print("hi")


obj=name()
obj.demo(10,20)

obj.data()
obj.data()

#
# # Constructors    don't need to call
# class students:
#     company_name = "Futura"  # class variable
#
#     def __init__(self, a, b):
#         self.name=a            # instance variable
#         print(a + b)
#         print(students.company_name)
#         print(self.name)
#
#
# obj = students(10, 20)
# # print(students.company_name)
# obj1=students(20,70)
