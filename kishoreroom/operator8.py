# class Course:
#     total_students=0
#     def __init__(self,student_name):
#         self.student_name=student_name
#     def enroll(self):
#         Course.total_students=Course.total_students+1
#         print(self.student_name)
#     @classmethod
#     def show_total(cls):
#         print(cls.total_students)
#     @staticmethod
#     def is_eligible(age):
#         return age>=18
# st=Course("kishore")
# st1=Course("kittu")
# st.enroll()
# st1.enroll()
# print(Course.is_eligible(20))
# print(Course.is_eligible(4))
# Course.show_total)


# class Book:
#     total_book=0
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author
#         Book.total_book=Book.total_book+1
#     @classmethod
#     def is_kittu(cls):
#         print(cls.total_book)  
#     def is_valid_titile(title):
#         return len(title)>=3
# st=Book("title","author")
# st1=Book("java","kittu")

# print(Book.is_valid_titile(st.title))
  
# Book.is_k





n=5
dc=0
c=0
k=n
while(n>0):
    r=n%10
    c=n**2
    n=n//10
if(c==n):
    print("kittu")
else:
    print("kishore")
    



    