# is__raining=True
# if is__raining==True:
#     print("take an umbrella")
# l=[1,2,3,[4,5],[6,5],10,12]
# l1=copy.dee
# l1[0]=10
# l1[3][1]=20
# l[4][1]=30
# print(l)
# print(l1)
import copy

l = [1, 2, 3, [4, 5]]
l1 = copy.deepcopy(l)

l1[0] = 10
l1[3][0] = 20

print( "l", l)
print(l1)