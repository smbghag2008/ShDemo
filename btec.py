
class Student:

    c = "B.Tech IT"

    def __init__(self, n):
        self.n = n

    def display(self):
        print("Name:", self.n)

    @classmethod
    def course(cls):
        print("Course:", cls.c)

    @staticmethod
    def msg():
        print("Welcome to Python Programming")


s = Student("Dev")

s.display()
Student.course()
Student.msg()
