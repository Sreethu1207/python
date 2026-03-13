# list comprehension
list1=[2,3,4,8,6,16,90,34,33]
list2=[i for i in list1]
print(list2)

even=[i for i in list1 if i%2==0]
print(even)

number=[i+2 for i in list1 if i%2==0]
print(number)


# set comprehension
set1={1,2,3,4,5,6}
set2={i+2 for i in set1}
print(set2)

# dictionary comprehension
dict1={i:i+1 for i in range(1,11)}
print(dict1)

# generator comprehension
input_gen=(1,2,3,4,5,6,7)
out_gen=(i for i in input_gen if i%2==0)
for i in out_gen:
    print(i)
