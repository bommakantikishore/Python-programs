# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def is_passed(self):
#         if(self.marks>40):
#             print("passed")
#         else:
#             print("failed")
# obj=Student("kishore",50)
# obj1=Student("kittu",10)
# obj.is_passed()
# obj1.is_passed()

class Employee:
    Company_name="techcorp"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_compny(cls,new_name):
        cls.company_name=new_name
        print(cls.company_name)
obj=Employee("kishore")
obj.change_compny("cvcorp")



# class Employee:
#     company_name="techcotp"
#     def __init__(self,name):
#         self.name=name
#     @classmethod
#     def change_company(cls,new_name):
#         cls.company_name=new_name
#         print(cls.company_name)
# obj=Employee("kishore")
# obj.change_company("cvcorp")