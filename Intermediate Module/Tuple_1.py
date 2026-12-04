# Tuple : Is similar to list. But immutable which cannot be modify or change after creation and surrounded by circle brackets
T1 = (10, 20, 30, 40, 50)
print(T1, type(T1), len(T1), sep = '\n')

# Tuple can be any datatypes
T2 = (10, 'Apples', True, 6.9)
print(T2)

# Items in a tuple can be print using [start : end : steps]
print(T1[:5])
print(T1[1:5])
print(T1[::-1])

# If want to modify or change the items convert the tuple into list. And make the changes
L = list(T1)
L.append(60)
L.pop(2)
L.insert(2, 'orange')
L[5] = 'Banana'
print(L)

Tuple = tuple(L)
print(Tuple)



