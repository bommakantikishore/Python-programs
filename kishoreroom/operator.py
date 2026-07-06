class Course:
    total_students = 0   # class variable

    def __init__(self, student_name):
        self.student_name = student_name   # instance variable

    def enroll(self):
        Course.total_students += 1

    @classmethod
    def show_total(cls):
        print("Total students:", cls.total_students)

    @staticmethod
    def is_eligible(age):
        return age >= 18


# Demo
s1 = Course("A")
s2 = Course("B")

s1.enroll()
s2.enroll()

Course.show_total()
print( Course.is_eligible(20))
print( Course.is_eligible(15))