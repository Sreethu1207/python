limit=int(input("enter a limit"))
number=[]
for i in range(limit):
    elements=int(input("insert a number"))
    position=int(input("insert a position"))
    number.insert(position,elements)
print(number)