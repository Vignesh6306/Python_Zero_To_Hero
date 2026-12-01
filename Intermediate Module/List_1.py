# List : ordered, Changeable, collections of different datatypes

L1 = [10,20,30]
L2 = ['vicky', 'Virat', 'Messi']
L3 = [1, 'Dhoni', True, 7.77]

print(L1, L2, L3, sep = '\n')

# How to create a list using range function -> list(range(start, end, step))
List = list(range(1, 20, 2))
n = 2
print(List * n)

# List starts with index value 0
List1 = [1,2,3,4,5]

# How to change the value in list
List1[0] = 10
List1[2] = 30
print(List1[:5])

# How to change list of values using [start : end : step]
List1[1:3] = ['Apple', 'Banana', 'Orange']
print(List1)