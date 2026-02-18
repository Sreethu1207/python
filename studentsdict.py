students = {
    "anu": {"age": 20, "course": "Python", "marks": [80, 90, 70]},
    "ram": {"age": 21, "course": "Java", "marks": [60, 75, 85]},
    "meera": {"age": 20, "course": "Python", "marks": [90, 95, 85]},
    "hari": {"age": 22, "course": "Django", "marks": [50, 60, 65]}
}
list1=[]
for i,j in students.items():
   mark= students[i]["marks"]
   total=sum(mark)
   print(total)
   students[i]["total"]=total
   if total>250:
       list1.append(total)
print(students)
print(list1)