from abc  import ABC,abstractmethod

class college(ABC):
    @abstractmethod
    def student1(self):
        pass


class department(college):
    def student1(self):
        print("student name")


obj=department()
obj.student1()