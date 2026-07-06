l=[15,20,26,35,27,19,19,35,34]
k=list(map(lambda x: (x*(9/5))+34,l))
print(k)
j=list(filter(lambda x:x%3==0,k))
print(j)
# from functools import reduce 
# m=lis
# l=[15,20,26,35,27,19,19,35,34]
# k=list(map(lambda x: (x*(9/5))+34,l))
# print(k)
# a=int(input())
# b=int(input())
# c=0
# class Student:
#     school_name = "ABC School"

#     @classmethod
#     def change_school(cls, name):
#         cls.school_name = name
#         print(cls.school_name)
# obj=Student()
# obj.change_school("dcd school")

# def greet(name="Guest"):
#     print("Hello", name)

# greet("kittu")
# greet()

# def kittu(number):
#     print(number ,"is", number*number)
# kittu(4)
# kittu(5)
# def outer():
#     def inner():
#         return "Hello Python"
#     return inner

# fun = outer()
# print(fun())

def fun(a,b):
    return a+b
print(fun(29,30))