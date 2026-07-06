# a=20
# b=20
# c=a+b
# print(c)
# a=20
# b=10
# print(a-b)
# a=3
# b=20
# print(a*b)
# a=20
# b=40
# print(a/b)
# a=30
# b=40
# # print(a//b)
# a=10 
# b=20
# print(a%b)

# a=20
# b=40
# c=22
# a=(a+b+c)
# print(a)
# print(b+c)
# print(a+c)

# n=int(input())
# for i in range(1,n+1,):
#     print("kishore")
    
# n=int(input())
# n1=int(input())
# for i in range(n,n1+1):
#     if n>n1:
#         print("kishore")
# kishore=1
# while kishore<=5:
#     print(kishore)
#     kishore%=1
# n = int(input())
# n=int(input())
# i=1
# while i <= n:
#     print("CVCORP")
#     i = i + 1
# i=1
# while i<=100:
#     print(i)
#     i=i*2
# i=100
# while i>=0:
#     print(i)
#     i=i-2
# from functools import reduce
# l=[15,20,26,35,27,19,35,34]
# reduce(lambda x,y:x+y,filter(lambda x:x%3==0,map(lambda x:x*9/5+32,l)),0)
# x=200
# def fun():
#     print(x+2000)
# fun()
# print(x)
x=200
# def fun():
#     global x
#     x=20
#     print("kishore",x)
# fun()
# print(x)n
# n=[]
# a=20
# b=40
# print(a>b and b>a)
# print(a<=b and a<=b)
# print(a>b or b>a)
# print(a==b or a>b)
# a=20
# b=40
# a+=b
# print(a)
# n=int(input())
# # fc=0
# for i in range(n,):
#     if(n%i==0):
#         fc=fc+1
#     if(fc==2):
#         print("prime number")
#     else:
#         print("not a prime number")

n=int(input())
num=n+1
while True:
    is_primr=True

    for i in range(2,num):
        if num%i==0:
            is_primr=False
            break 

    if is_primr:
        print(num)
        break 
    num+=1    
