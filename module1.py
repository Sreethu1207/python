# import module
# from module import sum,mul
from module import *


a=int(input("enter first number:"))
b=int(input("enter second number"))

# result=module.sum(a,b)
# print(result)

result=sum(a,b)
print(result)

x=int(input("enter number1:"))
y=int(input("enter number2:"))

# result2=module.mul(x,y)
# print(result2)

result2=mul(x,y)
print(result2)