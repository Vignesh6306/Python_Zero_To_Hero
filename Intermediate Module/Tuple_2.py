# How to unpack the tuples

T1 = (10,20,30)
x, y, z = T1
print(T1)

# If it has more items in the tuple use * to refer the remaining

T = (10,20,30, 'Alex', 'Bella', 'Catherine', 60)
A, B, *C = T # A -> 10, B -> 20, C -> The remaining
print(T)

# Concatenation, Index, & Count Methods using Tuple

a = (1, 2, 3)
b = (4, 5, 6)
c = a*2 + b*2
print(c)

print(c.count(1))
print(c.index(6))
