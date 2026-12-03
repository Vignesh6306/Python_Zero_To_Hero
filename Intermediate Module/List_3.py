L1 = [10,5,20,15,30,25]
L2 = ['Apple', 'Orange', 'areoplane', 'Banana', 'blue', 'Cherry', 'Apple']

# To find the index value of an elements inside the list use index(item)
print(L2.index('Cherry'))

# Use count() -> to count the repeatation of a items in list
print(L2.count('Apple'))

# To sort the elements use sort() -> along with key and function
L1.sort()
L1.reverse()
print(L1)

print(ord('A')) # use ord() -> To find the ascii value

L2.sort()
print(L2)

L2.sort(reverse=True)
print(L2)

# To copy a list use copy()
L3 = L1.copy()
print(L3)
