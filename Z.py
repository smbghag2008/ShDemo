
class X:

    def show(self):
        print("Class X")


class Y(X):

    def display(self):
        print("Class Y")


class Z(Y):

    def print_data(self):
        print("Class Z")


z = Z()

z.show()
z.display()
z.print_data()
