# class Company:

#     def __init__(self, companyname, employ, salery):
#         self.companyname = companyname      # Public
#         self._employ = employ               # Protected
#         self.__salery = salery              # Private

#     def show(self):
#         print("Company Name:", self.companyname)
#         print("Employee Name:", self._employ)
#         print("Employee Salary:", self.__salery)



# obj = Company("TCS", "Vishal", 50000)

# print("Company:", obj.companyname)

# print("Employee:", obj._employ)

# obj.show()



class Company:

    def __init__(self, companyname, employ, salery):
        self.companyname = companyname     # Public
        self._employ = employ              # Protected
        self.__salery = salery             # Private

    def show(self):
        print("Company Name:", self.companyname)
        print("Employee Name:", self._employ)
        print("Employee Salary:", self.__salery)


# runtime input
cname = input("Enter Company Name: ")
ename = input("Enter Employee Name: ")
sal = input("Enter Employee Salary: ")

obj = Company(cname, ename, sal)

print("Company:", obj.companyname)  
print("Employee:", obj._employ)     

obj.show()  