# a=0
# i=4
# while a<i:
#     print(a)
#     a=a+1
class A:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,y):
        return self.x+self.y
obj=A(20,520)
obj1=A(40,60)
print(obj+obj1)

    