# temperature=int(input())
# if (temperature>=25):
#     print("its warm")
# else:
#     print("Its Cold")    


class car:
    wheels=4
    def __init__(self,mileage):
        self.mileage=mileage
    def display_specs(self) :
        print(self.mileage,self.wheels)
    @classmethod
    def change_wheels(cls,newwheels):
        cls.wheels=newwheels
obj=car(40)
obj.display_specs()
car.change_wheels(6)
obj.display_specs()


