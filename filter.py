# (1)
# l=[1,2,3,4,5,5,6,9,10]
# k=list(filter(lambda x: x%2==0,l))
# print(k)

# (2)
# words = ["Apple", "banana", "Cherry", "dog", "Elephant", "fish"]
# capital_words = list(filter(lambda word: word[0].isupper(), words))
# print(capital_words)

(3)

# d={"apple":100,"banana":40,"cherry":150}
# k=list(filter(lambda x: d[x]>50,d))
# print(k)



# from functools import reduce
# print(reduce(lambda a, b: a + b, map(lambda x: x * 10, filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6]))))