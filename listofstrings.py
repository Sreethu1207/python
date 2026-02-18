string=[]
limit=int(input("enter the limit"))
for i in range(limit):
    items=input("enter the string")
    if items not in string:
        string.append(items)
print(string)


