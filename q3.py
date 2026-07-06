# from functools import reduce

# p=[15,20,26,35,27,19,19,35,34,]

# res=reduce(lambda acc,y:acc+y,
#            filter(lambda x:x%3==0,
#                   map(lambda c:(c*9/5)+32,p)))

# x=10
# if(x>0):
#     print("positive")





# class student:
#     total_students=0
#     # passing_marks=40
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#         student.total_students+=1
#     def result(self):
#         if self.marks>40:
#             return "pass"
#         else:
#             return "failed"
#     def curve_marks(self,percent):
#         self.marks+=self.marks*percent/100

#     @staticmethod
#     def grade(marks):
#         if marks>=80:
#             return "A"
#         elif marks>=60:
#             return "B"
#         elif marks>=40:
#             return "C"
#         else:
#             return "F"
# s=student("kishore",20)
# s2=student("kittu",35)
# s.curve_marks(10)
# s2.curve_marks(10)
# print(s.name, s.marks, s.result())

# # class product:
# #     tax_rate=10
# #     def __init__(self,name,price):
# #         self.name=name
# #         self.price=price
# #     def final_price(self):
# #         return self.price + (self.price *product.tax_rate/100)
# #     @classmethod
# #     def change_tax(cls,new_tax):
# #         cls.tax_rate=new_tax
#     @staticmethod
#     def valid_price(price):
#         return price>=0
# p1=product("pen",10)
# p2=product("book",100)
# print(p1.final_price())
# product.change_tax(20)
# print(p1.final_price())

# class Employee:
#     mini_exp=3
#     def __init__(self,name,exp,department):
#         self.name=name
#         self.exp=exp
#         self.department=department
#     def eligible(self):
#         return self.exp>=Employee.mini_exp
#     @classmethod
#     def update(cls,e):
#         cls.mini_exp=e
#     @staticmethod
#     def valid(d):
#         return d in ["HR", "Tech", "Admin"]
    
# e1 = Employee("A", 2, "HR")
# e2 = Employee("B", 5, "Tech")

# Employee.update(4)

# print(e1.name, e1.eligible(), Employee.valid(e1.department))
# print(e2.name, e2.eligible(), Employee.valid(e2.department))


# class Loan:
#     rate = 5

#     def __init__(self, name, amt):
#         self.name = name
#         self.amt = amt

#     def total(self):
#         return self.amt + self.amt * Loan.rate / 100

#     @classmethod
#     def update(cls, r):
#         cls.rate = r

#     @staticmethod
#     def eligible(s):
#         return s > 20000


# # Demo
# l = Loan("Ram", 10000)
# Loan.update(10)

# print(l.total(), Loan.eligible(25000))

    

# class Course:
#     total = 0
#     min_dur = 1

#     def __init__(self, title, dur):
#         self.title = title
#         self.dur = dur
#         self.students = 0
#         Course.total += 1

#     def enroll(self):
#         self.students += 1

#     @classmethod
#     def update(cls, d):
#         cls.min_dur = d

#     @staticmethod
#     def valid(d):
#         return d > 0


# # Demo
# c = Course("Python", 10)
# c.enroll()

# Course.update(5)

# print(c.students, Course.valid(c.dur))      

l=[1,2,3,[4,5]]
l1=l.copy()
l1[0]=10
l1[3][0]=20
print(l)
print(l1)