class students:
    school_name="jnmghss"

    def __init__(self,python,java,django):
        self.python=python
        self.java=java
        self.django=django

    def total_mark(self):
        total_marks=self.python+self.java+self.django
        print("total marks=",total_marks)

    @classmethod
    def school(cls):
        print("current school:",cls.school_name)
        cls.school_name="memunda hss"
        print("changed school name:",cls.school_name)

    @staticmethod
    def mark(mark):
        if mark>=40:
            print("pass")
        else:
            print("failed")


obj=students(50,40,35)
obj.total_mark()
obj.school()
obj.mark(34)







