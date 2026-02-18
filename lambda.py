
data=lambda a,b:print(a+b)
data(10,30)

even=lambda a:print("even") if a%2==0 else print("odd")
even(11)

list1=[1,2,3,4,5,6,7,8,9]
list2= list(filter(lambda x:x%2==0,list1))
print(list2)

list3=list(map(lambda x:x+2,list1))
print(list3)
