num1=10
num2=20
num1,num2=num2,num1 
# temp=num1     #10
# num1=num2     #20
# num2=num1     #10


# num1=num1+num2 
# num2=num1-num2 
# num1=num1-num2


# print(num1)
# print(num2)
class A:
    def _init_(self, a):
        self.a = a
        self.l=[1,2,3,4,5]
    def _str_(self):
        return f"object of A with a={self.a}"
    def _repr_(self):
        return f"{self.a}"
    def _call_(self,x):
        print(self.a+x)
    def _contains_(self,x):
        return x in self.l
    def _add_(self,o2):
        return o2.a-self.a
obj=A(20)
obj1=A(40)
print(obj1+obj1)#obj._add_(obj1)
l=[1,2,3,4,5]
obj+l
print(l)

obj1+l
print(l)
print(1 in obj)
print(id(obj))
obj(30)#50
print(obj)
print([obj])

