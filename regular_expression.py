import re

# search()
txt="hello welcome to futura"
# x=re.search("welcome",txt)
# print(x)
# if x:
#     print("yes")
# else:
#     print("no")

# findall()
y=re.findall("o",txt)
print(y)

# split()
z=re.split(" ",txt)
print(z)

# sub()
s=re.sub("a","9",txt)
print(s)

x=re.search("welcome",txt)
print(x)
print(x.span())
print(x.string)
print(x.group())



