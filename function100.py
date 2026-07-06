# def say_hello():
#     print("Welcome to Python!")
# say_hello()

# def add(a,b):
#     return a+b
# print(add(20,34))

# def area_of_rectangle(length,width):
#     return length*width
# print(area_of_rectangle(6,4))

# def multiply(a,b,c):
#     return a*b*c
# print(multiply(2,4,5))

# 1. Write a function that accepts a list and returns the sum of even numbers.
# def even(kishore):
#     s=0
#     for i in kishore:
#         if(i%2==0):
#             s=s+i
#     return s
# print(even([1,2,3,4,5,6]))
# def run_twice(func, value):
#     return func(func(value))

# # Example function
# def double(x):
#     return x * 2

# result = run_twice(double, 5)
# print(result)


# def compose(func1, func2, value):
#     return func2(func1(value))

# def double(x):
#     return x * 2

# def add5(x):
#     return x + 5

# print(compose(double, add5, 10))

# def run_thrice(func, value):
#     return func(func(func(value)))

# def add2(x):
#     return x + 2

# print(run_thrice(add2, 5))

# print(add2(add2(add2(5))))


x = 10
y = 20

def modify(a,b):
    global x, y
    x = a
    y = b

modify(100,200)

print(x)
print(y)
 