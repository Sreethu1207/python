students=[
    ("Anu", 20, "Python"),
    ("Ram", 21, "Java"),
    ("Hari", 20, "Python"),
    ("Meera", 22, "Django")
]
unique=list()
# for item in students:
#     course=item[2]
#     unique.add(course)
# print(unique)


for i in students:
    name,age,course=i
    if age==20:
        unique.append(name)
print(unique)