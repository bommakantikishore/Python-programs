

class Employee:
    company_name="techcotp"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_company(cls,new_name):
        cls.company_name=new_name
        print(cls.company_name)
obj=Employee("kishore")
obj.change_company("cvcorp")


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