# a=5
# b=10
# c=a+b
# print(c)
class Course:
    total_students=0
    def __init__(self,name):
        self.name=name
    def enroll(self):
        Course.total_students=Course.total_students+1
        print(self.name)
    @classmethod
    def show_total(cls):
        print(cls.total_students)
    @staticmethod
    def is_eligible(age):
        if age>18 :
            return "true"
        


st=Course("kishore")
st1=Course("kittu")

st.enroll()
st1.enroll()
Course.show_total()
print(Course.is_eligible(20))