METHOD OVERLOADING(deos not support in python)

# class A:
#     def show(self):
#         print("python")
#     def show(self,a):
#         print(a)
#     def show(self,a,b):   # only this code is works

#         print(a,b)
# a1=A()
# a1.show()
# a1.show(10)
# a1.show(10,20)



# METHOD OVERRIDING

# used for modifying or extend the parent class function in child class



# OPERATOR OVERLOADING


     # Dunder Method / Magic Method

class A:
    def _init_(self):
        self.x=int(input("Enter a number"))
    def _add_(self,other):
        return self.x+other.x
    def _sub_(self,other):
        return self.x-other.x

print(10+20)

a=A()
b=A()
print(a+b)
print(a-b)
print("12"+"13")   # possible using Magic Method

# Dunder Methods(Magic Methods):

# _add_
# _sub_