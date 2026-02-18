# count()
txt="hello welcome , hai welcome"
print(txt.count('welcome'))

# startswith()
print(txt.startswith("h"))
# endswith()
print(txt.endswith("hai"))

# capitalize()
string="python Is FUN"
print(string.capitalize())

# split()
print(txt.split(","))
print(txt.split())

# join()
list1=['a','b','c','d']
print(":".join(list1))
print("".join(list1))

# strip()
a="    banana mango  "
print(a.strip())

# replace()
b="hello welcome"
c=b.replace("hello","hai")
print(c)

# upper()
print(b.upper())
# lower()
l="PYTHON IS FUN"
print(l.lower())

# find and index
print(l.find('I'))
print(l.find('p'))
print(l.index('P'))
# print(l.index('p'))

# islower() and isupper()
print(l.islower())
print(l.isupper())

# isalpha()
str1="alph1"
print(str1.isalpha())

#isdigit()
str2='123'
print(str2.isdigit())

# isnumeric()
str3='9'
print(str3.isnumeric())

# isalnum()
str4='ab123.'
print(str4.isalnum())

