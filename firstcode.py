# d={"apple":100,"banana":40,"cherry":150}
# m=dict(filter(lambda x:x[1]>50,d.items() ))
# print(m)


from functools import reduce
k=['p','y','t','h','o','n']
m=(reduce(lambda x,y:x+y,k))
print(m)



# k=[10,350,10,350,20]
# m=list(map(id,k))
# print(m)

# l=[[1,2],[3,4],[5,6]]
# M=list(map(lambda x:x+[5],l))
# print(M)

# l=[1,2,3,4,5,6,7,9]
# import functools as f
# m=f.reduce(lambda x,y:x if x>y else y,l)
# print(m)

# import functools as f
# l=['p','y','t','h','o','n']
# m=str(f.reduce(lambda x,y:x+y,l))
# print(m)


# l=[1,2,3,4,5,6]
# k=list(map(lambda x:x+5,l))
# print(k)
# d={"apple":100,"banana":40,"cherry":150}
# m=dict(filter(lambda x:x[1]>50,d ))
# print(m)