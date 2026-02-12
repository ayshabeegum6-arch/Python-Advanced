# #
# class Person:
#     def __init__(self,n,a):
#         self.name=n
#         self.age=a
#     def show(self):
#         print(self.name,self.age)
# p1=Person("Arun",24)
# p2=Person("Amal",23)
#
#
# p1.show()
# p2.show()
#
#
# class Person:
#     def __init__(self,n,a):
#         print("Enter details")
#         self.name=n
#         self.age=a
#     def show(self):
#         print(self.name,self.age)
# p1=Person("Arun",24)
# p2=Person("Amal",23)
#
#
# p1.show()
# p2.show()
from platform import processor

# create a class named employee with attributes
# empid,name,age,place,salary,designation
# and methods --showdetails()
#      #prints name,age,empid,place of an emplooyee
# # getsalary()
# #prints salary of an employee
#
#
# class Employee:
#     def __init__(self,id,n,a,p,s,d):
#         self.empid=id
#         self.name=n
#         self.age=a
#         self.place=p
#         self.salary=s
#         self.designation=d
#     def showdetails(self):
#         print(self.empid,self.name,self.age,self.place,self.salary,self.designation)
#
#     def showsalary(self):
#         print(self.salary)
# e1=Employee(12,"manohar",23,"tvm",30000,"hr")
# e2=Employee(13,"arun",34,"mvpa",40000,"manger")
#
# e1.showdetails()
# e1.showsalary()
# # e2.showdetails()
# # e2.showsalary()
#
#
# # define a class named book with atrributes -bookid,title,authour,page,price,language
# # and methods
# # -getauthour()
# # -getprice()
# # -gettitle()
# # setauthour()
# # setprice()
# # settitle()
# ## create two objects b1 and b2 and call apropriate methods
#
#
#
# class Book:
#     def __init__(self):
#         self.bookid=int(input("enter the bookid"))
#         self.title =input("enter the title")
#         self.authour =input("enter the authour")
#         self.page = int(input("enter the page"))
#         self.price = int(input("enter the price"))
#         self.language = input("enter the language")
#
#     def getauthour(self):
#        print(self.authour)
#     def getprice(self):
#         print(self.price)
#     def gettitle(self):
#         print(self.title)
#     def setauthour(self):
#         self.authour = input("enter the authour")
#         print(self.authour)
#     def setprice(self):
#         self.price = int(input("enter the price"))
#         print(self.price)
#     def settitle(self):
#         self.title = input("enter the title")
#         print(self.title)
#
# b1=Book()
# b2=Book()
# b1.getauthour()
# b1.getprice()
# b1.gettitle()
# b1.setauthour()
# b1.setprice()
# b1.settitle()
# b2.getauthour()
# b2.getprice()
# b2.gettitle()
# b2.setauthour()
# b2.setprice()
# b2.settitle()

# define class named circle with attribute -radius
# and methodsx
# -getarea()
# -getperimeter()
# class Circle:
#     def __init__(self):
#         self.radius=int(input("enter the radius"))
#     def getarea(self):
#         area=3.14*self.radius**2
#         print(area)
#     def getperimeter(self):
#         perimeter=2*3.14*self.radius
#         print(perimeter)
#
# c1=Circle()
# c2=Circle()
#
# c1.getarea()
# c1.getperimeter()
#
# c2.getarea()
# c2.getperimeter()

# define a class named account  with atrributes
# -actname
# -aactnumber
# -balance
# and methods
# # -deposit()
# # -withdrawal()
# # -showbalance()
#

# class Account:
#     def __init__(self):
#         self.accountname=input("enter the accountname")
#         self.accountnumber=int(input("enter the accountnumber"))
#         self.balance=int(input("enter the balance number"))
#     def deposit(self):
#         self.deposit=int(input("enter the number"))
#         balance=self.deposit+self.balance
#         print(balance)
#     def withdrawal(self):
#         self.deposit=int(input("enter the number"))
#         balance=self.balance-self.withdrawal
#         print(withdrawal)
#     def showbalance(self):
#         print(self.balance)
# # a1=Account()
# # a1.deposit()
# # a1.withdrawal()
# # a1.showbalance()
#
#
# or
#
# x=Account()
# y=Account()
# l=[x,y]
# # for i in l:
# #     print(i.accountnumber,i.accountname,i.balance)
# for i in l:
#     i.showbalance()



#menu driven code for bank operation (using class and list)
#
#
# class Acc:
#     def _init_(self):
#         self.acctnumber = int(input("Enter the account number"))
#         self.acctname = input("Enter the account name")
#         self.balance = int(input("Enter the balance"))
#     def create(self):
#         self.name=input("Enter the account name")
#     def deposit(self):
#         dep=int(input("Enter the amount to be deposit"))
#         self.balance=self.balance+dep
#         self.show()
#     def withdraw(self):
#         w=int(input("Enter the amount to be withdraw"))
#         self.balance=self.balance-w
#         self.show()
#     def show(self):
#         print("Available balance",self.balance)
# a1=Acc()
#
# l=[]
# while(True):
#     print("1.create an account\n2.Deposit\n3.Withdraw\n4.show balance\n5.Exit")
#     ch=int(input("Enter the choice"))
#     if ch==1:
#         a=Acc()
#         l.append(a)
#         print(l)
#     elif ch==2:
#        number=int(input("enter the number"))
#        for i in l:
#            if i.acctnumber==number:
#                i.deposit()
#                break
#        else:
#            print("account does not exist")
#     elif ch==3:
#         number=int(input("enter the  account number"))
#         for i in l:
#             if i.acctnumber==number:
#                 i.withdrawal()
#                 break
#         else:
#             print("account doesnt exist")
#
#     elif ch==4:
#         number=int(input("enter the  account number"))
#         for i in l:
#             if i.acctnumber==number:
#                 i.showbalance()
#                 break
#         else:
#             print("account doesnt exist")
#
#
#     else:
#         exit()

#menu driven code -library operation
# 1.add a book
# 2.show all books
# 3.show details of a particular book
# 4.update a book
# 5delete a book
# 6.exit
#   bookid
#   title
#   author
#   price
#   pages
#   languages
#
# class Book:
#     def __init__(self):
#         self.bookid=int(input("enter the account id"))
#         self.title=input("enter the title")
#         self.authour=input("enter the author name")
#         self.price=int(input("enter the price"))
#         self.pages=int(input("enter the pages"))
#         self.languages=input("enter the language")
#
#     def showdetails(self):
#         print(self.bookid,self.title,self.author,self.price,self.pages,self.languages)
#     def updatebook(self):
#         self.bookid = int(input("enter the account id"))
#         self.title = input("enter the title")
#         self.authour = input("enter the author name")
#         self.price = int(input("enter the price"))
#         self.pages = int(input("enter the pages"))
#         self.languages = input("enter the language")
#         print("updated")
#     def deletebook(self):
#         l.remove(self)
#         print("book deleted")
#
# b=Book()
# l=[]
# while(True):
#     print("1.add a book\n2.show all book\n3.show details of a particular book \n4.update a book\n5.delete a book\n6.exit")
#     ch=int(input("Enter the choice"))
#     if ch==1:
#         b=Book()
#         l.append(a)
#         print(l)
#     elif ch==2:
#        number=int(input("enter the number"))
#        for i in l:
#                i.showdetails()
#                break
#        else:
#            print("book does not exist")
#
#     elif ch==3:
#         number=int(input("enter the  book id"))
#         for i in l:
#             if i.bookid==number:
#                 i.showdetails()
#                 break
#         else:
#             print("book doesnt exist")
#
#     elif ch==4:
#         number=int(input("enter the  book id"))
#         for i in l:
#             if i.bookid==number:
#                 i.updatebook()
#                 break
#         else:
#             print("book doesnt exist")
#
#     elif ch==5:
#         number=int(input("enter the  book id"))
#         for i in l:
#             if i.bookid==number:
#                 i.deletebook()
#                 break
#         else:
#             print("book doesnt exist")
#
#
#     else:
#         exit()
# Write a Python program using class methods and a looping menu to manage student records.
#
# Menu:
#
# 1. Add student (roll no,name, marks)
# 2. Display all students
# 3. Delete a student
# 4. Update marks of a student
# 5. Search student by name
# 6.Exit
#
#
# class Student:
#     def __init__(self):
#         self.rollno=int(input("enter the account id"))
#         self.name=input("enter the title")
#         self.mark=int(input("enter the author name"))
# def showdetails(self):
#         print(self.rollno,self.name,self.mark)
# def deletestudent(self):
#         l.remove(self)
#         print("student deleted")
#
# def updatestudent(self):
#         self.mark = int(input("enter the author name"))
#         print("updated")
#
#
# s=Student()
# l=[]
# while(True):
#     print("1.add a studentbook\n2.show all student\n3.delete a student \n4.update mark of a student\n5.search student\n6.exit")
#         ch=int(input("Enter the choice"))
#         if ch==1:
#             b=Student()
#             l.append(a)
#             print(l)
#
#         elif ch==2:
#              number=int(input("enter the number"))
#              for i in l:
#                  i.showdetails()
#                   break
#               else:
#                   print("student does not exist")
#
#         elif ch==3:
#                 number=int(input("enter the  book id"))
#                 for i in l:
#                       if i.rollno==number:
#                             i.deletestudent()
#                             break
#                       else:
#                            print("student doesnt exist")
#
#
#            elif ch==4:
#                 number=int(input("enter the  roll no"))
#                 for i in l:
#                      if i.name==number:
#                      i.displaystudent()
#                     break
#                 else:
#                      print("student doesnt exist")
#
#
#          else:
#               exit()



# class Parent:
#     def m1(self):
#         print("in method m1")
#     def m2(self):
#         print("in method m2")
# # p=Parent()
# # p.m1()
# # p.m2()
# # p.m3()
#
# class Child(Parent):
# #we redifine the function that is already defibne inside parent
#inorder to modify or extend the functionality of parent in child class
#     def m1(self):
#         super().m1()
#         print("in child class")
#     def m3(self):
#         print("in method m3")
#
# c=Child()
# c.m1()
# c.m2()
# c.m3()



#
# class Person:
#     def __init__(self):
#         self.name=input("enter the name")
#         self.age=int(input("enter the age"))
#     def show(self):
#         print(self.name,self.age)
# class Student(Person):
#     def __init__(self):
#         super().__init__()
#         self.rollno=int(input("enter the rollno"))
#         self.course=input("enter the course")
#     def show(self):
#         super().show()                                   #callls show() defined in parent
#         print(self.rollno,self.course)
# s=Student()
# s.show()                                                  #calls show() function defined in child class
#
#
#
# class Company:
#     def __init__(self):
#         self.company_name=input("enter the company name")
#     def show(self):
#         print(self.company_name)
# class Employee(Company):
#     def __init(self):
#         super().__init__()       #or
#           Company.__init__(self)
# #         self.employee_name=input("enter the employee name")
# #         self.age=int(input("enter the age"))
# #         self.employee_id=int(input("enter the id"))
# #         self.salary = int(input("enter the id"))
# #     def get_salary(self):
# #         print(self.salary,self.employee_id)
# #
# #     def show(self):
# #         super().show()
#                or
#           Company.show(self)
#         print(self.employee_name,self.age,self.employeeid)
#
# e=Employee()
# e.show_Company()
# e.get_salary()


#multiple inheritance

class Hospital:
    def __init__(self):
        self.hospital_name=input("enter the name")
    def show(self):
        print(self.hospital_name)
class Department:
    def __init__(self):
        self.department=input("enter the name")
    def show(self):
        print(self.department)
class Patient(Hospital,Department):
    def __init__(self):
        self.name=input("enter the name")
        self.age=int(input("enter the age"))
        self.gender=input("enter the gender")
        self.admission_date=int(input("enter the date"))
        self.bed_no=int(input("enter the number"))
        self.discharge_date=""
    def full_summary(self):
        Hospital.show(self)
        Department.show(self)
        print(self.name,self.age,self.gender,self.admission_date,self.bed_no)
        if(self.discharge!=" ")
            print(self.discharge)
    def set_discharge(self):
        discharge_date=int(input("enter the date"))
        print(self.discharge_date)


p=Patient()
p.show_hospital()
p.show_depatment()
p.full_summary()
p.set_discharge()



class Company:
    def _init_(self):
        self.cname=input("Enter the company name")
    def show_company(self):
        print(self.cname)
class Development(Company):
    def _init_(self):
        super()._init_()
        self.dname=input("Enter the developer name")
    def show_development(self):
        print(self.dname)
class Testing(Company):
    def _init_(self):
        super()._init_()
        self.tname=input("Enter the tester name")
    def show_testing(self):
        print(self.tname)
class Project(Development,Testing):
    def _init_(self):
        Development._init_(self)
        Testing._init_(self)
        self.pname=input("Enter the project name")
    def show_project(self):
        print(self.pname)
    def show_details(self):
        Company.show_company(self)
        Development.show_development(self)
        Testing.show_testing(self)
        print(self.pname)

p=Project()
p.show_company()
p.show_development()
p.show_testing()
p.show_project()
p.show_details()





