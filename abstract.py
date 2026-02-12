# from abc import ABC,abstractmethod
#
# class Shape(ABC):
#      @abstractmethod
#      def area(self):
#          pass
#
#      @abstractmethod
#      def perimeter(self):
#          pass
#
#
#
# class Circle(Shape):
#      def __init__(self):
#               self.radius=int(input("enter the radius"))
#      def area(self):
#               a=3.14*self.radius**2
#               print("Area",a)
#
#      def perimeter(self):
#               p=2*(self.length+self.breadth) getsalllary(
#               print("perimeter",p)
# c=Circle()
# c.area()
# c.perimeter()
#
#
# class Rectangle(Shape):
#     def __init__(self):
#         self.radius = int(input("enter the radius"))
#
#     def area(self):
#         a =self.length
#         print("Area", a)
#
#     def perimeter(self):
#         p = 2 * (self.length + self.breadth)
#         print("perimeter", p)
#
#
# r= Rectangle()
# r.area()
# r.perimeter()

from abc import ABC,abstractmethod
class Employee(ABC):
    def __init__(self):
        self.empid=int(input("enter the number"))
        self.name=input("enter the name")
        self.age=int(input("enter the age"))



    class Fixedsalary(Employee):
        def __init__(self):
            super().__init__()
            self.monthly_salary=int(input("enter the salary"))
        def getsalary(self):
            print("salary",self.monthly_salaary)
    class HourlySalary(Employee):
        def __init__(self):
            super().__init__()
            self.rate=int(input("enter the rate"))
            self.hours=int(input("enter the hours"))
            print("salary", self.monthly_salaary)

h=HourlySalary()
h.getsalary()


l=[]
while(1):
    print("Payroll App")
    print("2.Add Employee")
    print("3.Salary details")
    print("3.Exit")

    ch=int(input("enter the choice"))
    if ch==1:
        type=input("enter the type of employee")
        if type=="hourly"
            e=hourlySalary()
            l.append(e)
        else:
            e=FixedSalary()
            l.append(e)
    elif ch==2:
        id=int(input("enter the id"))
        for i in l:
           if i.empid==id:
              i.getsalary()
              break
        else:
            print("Employee does not exist")
    else:
             exit()





