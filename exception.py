x = 10
y = "sreethu"
try:
    z = x/y
    print(z)

except ZeroDivisionError:
    y = 1
    print(x+y)

except NameError:
    print(x+y)

except Exception as e:
    print("except block",e)

finally:
    print("final-block")


