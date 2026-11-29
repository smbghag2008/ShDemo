
class Student:

    def __init__(self, n, a):
        self.n = n
        self.a = a

    def display(self):
        print("Name:", self.n)
        print("Age:", self.a)


s = Student("Dev", 18)
s.display()
