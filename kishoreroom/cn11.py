
# score=int(input())

# if(score>=65):
#     print("pass")
# else:
#     print("fail")



#{10}
class Student:
    passing_marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def result(self):
        if self.marks>=40:
            print(self.name,"pass")
        else:
            print(self.name,"falie")
    @classmethod
    def update_passing_marks(cls, new_marks):
        cls.passing_marks=new_marks
    @staticmethod
    def grade_category(marks):
        if marks>=80:
            return "A"
        elif(marks>=50):
            return "B"
        else:
            return "c"
st=Student("kishore",50)
st1=Student("kittu", 30)

st.result()
st1.result()

print(st.name,"Greade",st.grade_category(st.marks))
print(st1.name,"Greade",st1.grade_category(st1.marks))

Student.update_passing_marks(50)

st.result()
st1.result()
