# def add(lst):
#    lst.append(10)

# numbers=[1,2,3]
# add(numbers)
# print(numbers)

        
# class Vehicle:
#     service_rate = 5   # per km (class variable)

#     def __init__(self, model, km, history, year):
#         self.model = model
#         self.km = km
#         self.history = history
#         self.year = year

#     def service_charge(self):
#         return self.km * Vehicle.service_rate

#     @classmethod
#     def update_rate(cls, new_rate):
#         cls.service_rate = new_rate

#     @staticmethod
#     def is_eligible(year):
#         return (2026 - year) <= 15


# # Demo
# v1 = Vehicle("Honda", 1000, "good", 2015)
# v2 = Vehicle("Toyota", 2000, "avg", 2005)

# print(v1.service_charge())
# print(v2.service_charge())

# Vehicle.update_rate(10)

# print(v1.service_charge())

# print(Vehicle.is_eligible(2015))
# print(Vehicle.is_eligible(2005))

#8
# class HotelRoom:
#     base_price = 1000

#     def __init__(self, room_no, nights, guest)
#         self.room_no = room_no
#         self.nights = nights
#         self.guest = guest

#     def total_bill(self):
#         return self.nights * HotelRoom.base_price

#     @classmethod
#     def update_price(cls, price):
#         cls.base_price = price

#     @staticmethod
#     def valid_nights(n):
#         return isinstance(n, int) and n > 0


# # Demo
# r1 = HotelRoom(101, 2, "Ram")
# r2 = HotelRoom(102, 3, "Sam")

# print(r1.total_bill())

# HotelRoom.update_price(1500)

# print(r1.total_bill())

# print(HotelRoom.valid_nights(3))
# print(HotelRoom.valid_nights(-1))


# class LibraryMember:
#     total_members = 0
#     borrow_limit = 3

#     def __init__(self, name):
#         self.name = name
#         self.books = 0
#         LibraryMember.total_members += 1

#     def borrow(self, title):
#         if LibraryMember.valid_title(title) and self.books < LibraryMember.borrow_limit:
#             self.books += 1
#             print(self.name, "borrowed", title)
#         else:
#             print("Cannot borrow")

#     @classmethod
#     def update_limit(cls, limit):
#         cls.borrow_limit = limit

#     @staticmethod
#     def valid_title(title):
#         return isinstance(title, str) and len(title) > 0 and len(title) < 50


# # Demo
# m1 = LibraryMember("A")
# m2 = LibraryMember("B")

# m1.borrow("Python")
# m1.borrow("Math")

# LibraryMember.update_limit(5)

# m1.borrow("Science")

# print(LibraryMember.total_members)



# class Member:
#     bmi_limit = 25

#     def __init__(self, name, height, weight):
#         self.name = name
#         self.height = height
#         self.weight = weight

#     def bmi(self):
#         return self.weight / (self.height ** 2)

#     def status(self):
#         if self.bmi() <= Member.bmi_limit:
#             return "Fit"
#         else:
#             return "Not Fit"

#     @classmethod
#     def update_limit(cls, limit):
#         cls.bmi_limit = limit

#     @staticmethod
#     def valid(hw):
#         return isinstance(hw, (int, float)) and hw > 0


# # Demo
# p1 = Member("John", 1.7, 60)
# p2 = Member("Sam", 1.6, 80)

# print(p1.bmi(), p1.status())
# print(p2.bmi(), p2.status())

# Member.update_limit(23)

# print(p1.status())

# print(Member.valid(1.7), Member.valid(-2))