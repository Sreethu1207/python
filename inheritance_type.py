# multilevel inheritance
# class parent:
#
#     def method1(self):
#         print("parent class")
#
#
# class child(parent):
#
#     def method2(self):
#         super().method1()
#         print("child class")
#
#
# class grandchild(child):
#
#     def method3(self):
#         super().method2()
#         print("grandchild class")
#
#
# obj=grandchild()
# obj.method3()


# multiple inheritance
# class college:
#     def __init__(self,college_name):
#         self.college_name=college_name
#
#     def method1(self):
#         print("college name:",self.college_name)
#
# class school:
#     def __init__(self,school_name):
#         self.school_name=school_name
#
#     def method2(self):
#         print("school name:",self.school_name)
#
#
# class student(college,school):
#     def __init__(self,college_name,school_name,student_name):
#         self.student_name=student_name
#         college.__init__(self,college_name)
#         school.__init__(self,school_name)
#
#     def method3(self):
#         print("student name:",self.student_name)
#
#
# obj =student("Sreenarayana college","JNMGHSS","Sreethu")
# obj.method3()
# obj.method2()
# obj.method1()


# hierarchical inheritance
class student:
    def __init__(self,name):
        self.name=name

    def method1(self):
        print("student name:",self.name)


class college(student):

    def __init__(self,college_name,name):
        self.college_name=college_name
        super().__init__(name)

    def method2(self):
        print("college name:",self.college_name)


class course(student):

    def __init__(self,course):
        self.course=course

    def method3(self):
        print("course:",self.course)


class mark(student):
    def __init__(self,marks):
        self.marks=marks

    def method4(self):
        print("marks:",self.marks)


obj1=college("KUC","sreethu")
obj1.method1()
obj1.method2()
obj2=course("computer science")
obj2.method3()
obj3=mark({"python":35,"java":36})
obj3.method4()