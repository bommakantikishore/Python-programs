# k=[[1,2],[3,4],[5,6]]
# m=list(map(lambda x:x+[5],k))
# print(m)


# d={"apple":100,"banana":40,"cherry":150}
# k=dict(filter(lambda x:x[1]>50,d.items()))
# print(k)

# d={"apple":100,"banana":40,"cherry":150} 
# k=list(filter(lambda key:d[key]>50,d))
# print(k)

# a=[1,2,3,4]
# b=[10,20,30,40]
# k=list(map(lambda x,y:x+y,a,b))
# print(k)


m=[12,15,7,18,20,21,25]
k=list(filter(lambda x:(x%3==0)!=(x%5==0),m))
print(k)

# from functools import reduce
# l=[1,2,3,4]
# k=(reduce(lambda x,y:x+y,l,10))
# print(k)

# nums = [[1, 2], [3, 4], [5, 6]]

# result = list(map(lambda x: x.append(10), nums))

# print("Result:", result)
# print("Nums:", nums)


# from functools import reduce
# m=[1,2,3,4,5]
# k=(reduce(lambda x,y:x*y,m))
# print(k)

# from functools import reduce
# l=["cat","elephant","dog","rhinoceros"]
# k=reduce(lambda x,y:x if len(x)>len(y) else y,l)
# print(k)


# f=(c*9/5)+32
l=[30,20,40,45,5]
k=list(map(lambda x:(x*9/5)+32,l))
print(k)