class student:
    def __init__(self, std_id, name):
        self.std_id = std_id
        self.name = name



class GraduateStudent(student):
    def __init__(self, course):
        self.course = course


class StudentSystem():
    def __init__(self):
        self.details={}

    def add(self):
        self.std_id = int(input("enter the student id:"))
        self.name = input("enter the student name:")
        self.course = input("enter the course")
        graduate=input("graduate student or normal student:(y/n):")
        if graduate=='y':
            graduate='yes'
        else:
            graduate='no'
        self.details[self.std_id] = {
            'name': self.name,
            'course': self.course,
            'graduate': graduate
        }
        print("student added successfully")

    def search(self):
        self.std_id = int(input("enter the student id"))
        if self.std_id in self.details:
            print("student exist")
        else:
            print("student not exist")

    def delete(self):
        self.std_id = int(input("enter the student id"))
        if self.std_id in self.details:
            del self.details[self.std_id]
        else:
            print("student not exist")

    def show(self):
        print(self.details)

    def choices(self):
        while True:
            choice=input("1.Add student\n2.search student\n3.delete student\n4.show all students\n5.exit \nenter the choice:")
            if choice=='1':
                self.add()
            elif choice=='2':
                self.search()
            elif choice=='3':
                self.delete()
            elif choice=='4':
                self.show()
            elif choice=='5':
                break
            else:
                print("invalid  choices")


obj=StudentSystem()
obj.choices()



