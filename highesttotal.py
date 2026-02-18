students = [
    {"name": "Anu", "course": "Python", "marks": 80},
    {"name": "Ram", "course": "Java", "marks": 70},
    {"name": "Meera", "course": "Python", "marks": 90},
    {"name": "Hari", "course": "Django", "marks": 60},
    {"name": "Kiran", "course": "Java", "marks": 85}
]
dict1={}
for i in students:
    course=i["course"]

    marks = i["marks"]

    if course in dict1:
        dict1[course]+=marks

        print(dict1[course])

    else:
        dict1[course]=marks
        # print(dict1)
# print(dict1)


