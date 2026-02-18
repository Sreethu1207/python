dict1={"name":"sreethu","age":23}
# for i in dict1.keys():
#     print(i)
# for j in dict1.values():
#     print(j)
# for i,j in dict1.items():
#     print(i,j)


# change dictionary item
dict1["name"]="Arya"
print(dict1)

# add new elements
dict1["course"]="python"
print(dict1)

# update dictionary item using update method
dict1.update({"mark":35})
print(dict1)

# pop delete an item using key
dict1.pop("course")
print(dict1)

dict1.popitem()  # delete the last element in a dictionary
print(dict1)

del dict1["age"] # delete a dictionary or  specific element
# del dict
print(dict1)

dict1.clear() # clear dictionary elements
print(dict1)

# copy
dict2={"name":"sreethu","age":23}
dict3=dict2.copy()
print(dict3)

# nested dictionary
myFamily={"child1":{"name":"sreethu","age":23},"child2":{"name":"sreenandha","age":18}}
print(myFamily)
print(myFamily["child1"])
print(myFamily["child2"]["age"])