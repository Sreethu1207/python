try:
    x=int(input("enter first number"))
    y=int(input("enter second number"))
    z=x/y
    print(z)
except ValueError:
    print("not a valid number")
except ZeroDivisionError:
    print("zero division error")