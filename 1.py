# class greet:
#     def g(self, name):
#         print("Hello", name)

# obj = greet()
# a = input("Enter your name: ")
# obj.g(a)

class greet:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def g(self):
        print("Hello", self.name)
        print("Department:", self.department)


a = input("Enter your name: ")
d = input("Enter your department: ")

obj = greet(a, d)
obj.g()