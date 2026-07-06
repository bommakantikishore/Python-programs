#(1)
# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def is_passed(self):
#         if(self.marks>40):
#             print("True")
#         else:
#             print("false")
# obj=Student("kishore",50)
# obj1=Student("kittu",30)
# obj.is_passed()
# obj1.is_passed()

#2
# class Employee:
#     company_name = "TechCorp"
#     def __init__(self,name):
#         self.name=name
#     @classmethod
#     def change_company(cls, new_name):
#         cls.company_name=new_name
#         print(cls.company_name)
# obj=Employee("kishore")
# obj.change_company("cvcorp")

#3
class MathOps:
    @staticmethod
    def is_even(num):
        if(num%2==0):
            print("true")
        else:
            print("false")
obj=MathOps()
obj.is_even(2)
obj1=MathOps()

# obj1is_even(3)

#10
# class Student:
#     passinge_marks=40
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def result(self):
#         if(self.marks>40):
#             return "true"
#         else:
#             return "marks"
#     @classmethod
#     def update_passing_marks(cls, new_marks):
#         cls.passinge_marks=new_marks
#     @staticmethod
#     def grade_category(marks):
#         if marks>=80:
#             return "A"
#         elif marks>=50:
#             return "B"
#         else:
#             return "c"
# st=Student("kishore",80)
# st1=Student("kittu",20)
# print(st.result())
# print(st1.result())

# print(st.grade_category(st.marks))

# Student.update_passing_marks(50)
# print()

#{8}

class Course:
       total_students=0
       def __init__(self,name):
              self.name=name
       def enroll(self):
              Course.total_students=Course.total_students+1
              print(self.name)
       @classmethod
       def show_total(cls):
              print(cls.total_students)
       @staticmethod
       def is_eligible(age):
              if age>=18:
                     return "True"
st=Course("kishore")
st1=Course("kittu")
st.enroll()
st1.enroll()
Course.show_total()

#{7}
# class Emoployee:
#     bonus_rate = 0.1
#     def __init__(self,name,base_salary):
#         self.name=name
#         self.base_salary=base_salary
#     def final_salary(self):
#         return self.base_salary + (self.base_salary * Emoployee.bonus_rate)
#     @classmethod
#     def update_bonus(cls, new_rate):
#         cls.bonus_rate=new_rate
#     @staticmethod
#     def  is_valid_salary(sal):
#         return sal>0
    
# st=Emoployee("kishore",100000)
# st1=Emoployee("kittu",200000)
# print(st.final_salary())
# print(st1.final_salary())

# Emoployee.update_bonus(0.2)

# print(st.final_salary())
# print(st1.final_salary())

# print(Emoployee.is_valid_salary(20000))
# print(Emoployee.is_valid_salary(-2000))     







    


       


               
        
              
                    






     