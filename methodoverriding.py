class college:
    def add(self, name):
        print(name)


class student(college):
    def add(self, name):
        college.add(self, name)
        print("child method")


obj = student()
obj.add("sreethu")
