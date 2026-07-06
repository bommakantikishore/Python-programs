# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def is_passed(self):
#         if(self.marks>40):
#             print(True)
#         else:
#             print("failed")
# obj=student("bhaskar",50)
# obj1=student("guru",10)
# obj.is_passed()
# obj1.is_passed()
#2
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
# # obj.nameis
#3

class MathOps:

    @staticmethod
    def is_even(num):
        if(num%2==0):
            return True
        return False
obj=MathOps()
print(obj.is_even(5))
print(MathOps.is_even(8))

# class Car:
#     wheels=4
#     def __init__(self,mileage):
#         self.mileage=mileage
#     def display_specs(self):
#         print(self.mileage,self.wheels6
# obj=Car(40)
# obj.display_specs()


# class Car:
#     wheels=4
#     def __init__(self,mileage):
#         self.mileage=mileage
#     def display_specs(self):
#         print(self.mileage,self.wheels)
#     @classmethod
#     def change_wheels(cls,newwheels):
#         cls.wheels=newwheels
# obj=Car(40)
# obj.display_specs()
# Car.change_wheels(6)
# obj.display_specs()


# class Temperature:
#     def __init__(self,celsius):
#         self.celsius=celsius
#     @staticmethod
#     def to_fahrenheit(c):
#         f=c*(9/5)+32
#         print(c)
#         print(f)
    
#     def show_conversion(self):
#         self.to_fahrenheit(self.celsius)
# obj=Temperature(2)
# obj.show_conversion()   

class Temperature:
    def __init__(self,celsisus):
        self.celsisus=celsisus
    @staticmethod
    def to_fahrenheit(c):
        f=c*(9/5)+32
        print(c)
        print(f)
    def show_conversion(self):
        self.to_fahrenheit(self.celsisus)
obj=Temperature(2)
obj.show_conversion()
        


class Book:
    total_books=0
    def __init__(self,title,author):
        self.title=title
        self.author=author
        Book.total_books+=1
    @classmethod
    def from_string(cls,book_str):


    @staticmethod
    def is_valid(































































































    )
