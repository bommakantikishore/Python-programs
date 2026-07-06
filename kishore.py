# a=int(input())
# b=int(input())
# if(a<=0 or b<=0):
#     print("Invalid Inputs")
# else:
#     c=0
#     if(a%2)==0:
#         c=a+2
#     else:
#         c=a+1
#     for i in range(c,b,4):
#         print(i,end=' ')


# 

# n=int(input())
# n1=int(input())
# s=0
# c=0
# ac=0
# k=0
# if(n==0 or n1==0):
#     print("Invalid inputs.")
# else:
#     n=abs(n)
#     n1=abs(n1)
#     if(n>n1):
#         n,n1=n1,n
#     for i in range(n,n1+1):
#         rev=0
#         t=i
#         dc=len(str(i))
#         while(t>0):
#             r=t%10
#             rev=rev+r**dc
#             t=t//10
#         if(rev==i):
#             ac=ac+1
#             if(ac%2==1):
#                 c=c+1
#                 s=s+i
#                 k=k+1
#                 if(c==1):
#                     print("Average of Alternative Armstrong Numbers in the Given Range is ( ",end="")
#                 if(c>1):
#                     print(end=" + ")
#                 print(i,end="")
#     if(c==0):
#         print("No Armstrong Numbers in a Given Range")
#     else:
#         print(f" ) / {c}= {s/c}")
            
            
# n=int(input())
# a,b=0,1
# c=0
# for i in range(1,n+1):
#     c=c+1
#     d=a+b
#     a=b
#     b=d
#     break
# if(c==1):
#     print("kishore")
# else:
#     print("kittu")



n=4
a,b=0,1
c=0
for i in range(1,n+1):
    if(i==n):
        c=c+1
        break
    d=a+b
    a=b
    b=d
if(c==1):
    print("kishore")
else:
     print("kittu")
