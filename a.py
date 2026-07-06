# # # a=int(input())
# # # l=[]
# # # for i in range(a):
# # #     l.append(int(input()))
# # # print(l)    
# # a=[1,2,3,4,5]
# # k=list(filter(lambda x: x%3==0 or x%5==0 and not(x%3==0 and x%5==0),a))
# # print(k)
# def fun(**z):
#     print(z,end=' ')
# z=({"kishore":20,"kittu":30,"kitt13":40})
# fun(**z)



# *
# **
# ***
# ****
# *****


# n=5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#             print("*",end=" ")
#     print()l

def f1(n1, *s):
    print("n1 =", n1)

    for x in s:
        print(x,)

f1(10)
f1(10, 20, 30, 40)
f1(10, "A", 30, "B")