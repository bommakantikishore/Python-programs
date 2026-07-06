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