# def counter():
#     count = 0
#     def inner():
#         nonlocal count
#         count += 1
#         return count
#     return inner
# c = counter()
# print(c())
# print(c())
# print(c())
# print(c())




def counter():
    count = 0

    def increment():
        nonlocal count
        # count
        count += 1
        print(count)

    increment()
    increment()
    increment()

counter()


def counter():
    count=2
    def fun():
        nonlocal count
        count=count+1
        print(count)
    fun()
    fun()
    fun()
counter()