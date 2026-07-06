# n=int(input())
# for i in range(1,n+1):
#     print(i)
#(7)
class Employee:
    bonus_rate = 0.1
    def __init__(self,name, base_salary):
        self.name=name
        self.base_salary=base_salary
    def final_salary(self):
        return self.base_salary + (self.base_salary * Employee.bonus_rate )
    @classmethod
    def update_bonus(cls,new_rat):
        cls.bonus_rate=new_rat
    @staticmethod
    def is_valid_salary(sal):
        return sal>0
emp=Employee("kishore",20000)
emp1=Employee("kittu",30000)

print(emp.final_salary())
print(emp1.final_salary())
 
Employee.update_bonus(0.2)

print(emp.final_salary())
print(emp1.final_salary())

print(Employee.is_valid_salary(100000))
print(Employee.is_valid_salary(-500))


