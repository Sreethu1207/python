limit=int(input("enter the limit"))
numbers=[]
for i in range(limit):
    elements=int(input("enter the numbers"))
    numbers.append(elements)
    set1=set(numbers)
    numbers=list(set1)
print(numbers)