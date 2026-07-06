# n=int(input())
# if(n>0):
#     print("it' warm")
# else:
#     print("not")
# class Book:
#     total_books=0
#     def __init__(self,title,auther):
#         self.title=title
#         self.auther=auther
#         Book.total_books=Book.total_books+1
#     @classmethod
#     def from_string(cls, book_str):
#         title,author= book_str.split('-')




class Book:
    total_books = 0   # class variable

    def __init__(self, title, author):
        self.title = title      # instance attribute
        self.author = author    # instance attribute
        Book.total_books += 1   # increment total books

    # class method to create object from string
    @classmethod
    def from_string(cls, book_str):
        title, author = book_str.split("-")
        return cls(title, author)

    # static method to validate title
    @staticmethod
    def is_valid_title(title):
        return len(title) >= 3


# ----------- Using the class ------------

# create book objects
b1 = Book("Python", "Guido")
b2 = Book.from_string("Java-James")

# check title validity
print(Book.is_valid_title("Py"))      # False
print(Book.is_valid_title("Python"))  # True

# display details
print(b1.title, b1.author)
print(b2.title, b2.author)

# total books
print( Book.total_books)