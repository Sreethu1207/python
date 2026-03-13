# list1=['cat','car','fear','center']
# list2=['cat', 'dog', 'shatter', 'donut', 'at', 'todo', '']
list1=[]
limit=int(input("enter the limit"))
for i in range(limit):
    elemets=input("enter the string:")
    list1.append(elemets)
print(list1)
longest=""
for i in list1:
    if len(i)>len(longest):
        longest=i
print(longest)

