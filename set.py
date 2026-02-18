set1={"apple","banana","cherry",1,2,3}
print(set1)

set1.add("orange")
print(set1)

x={"apple","banana","cherry"}
y={"orange","plum","cherry"}
x.update(y)
print(x)

x.remove("apple")
print(x)

x.discard("orange")
print(x)

x.pop()
print(x)

x.clear()
print(x)

del y
print(y)
