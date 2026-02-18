tuple1=("apple","banana","cherry",1,3)
print(tuple1)
print(tuple1[3])

list1=list(tuple1)
print(list1)
list1[1]=10
print(list1)
tuple1=tuple(list1)
print(tuple1)