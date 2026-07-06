class MathOps:
    @staticmethod
    def is_even(num):
        if(num%2==0):
            return "True"
        else:
            return "False"
obj=MathOps()
print(obj.is_even(6))
print(MathOps.is_even(7))