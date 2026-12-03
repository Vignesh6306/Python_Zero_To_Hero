# Use dir to know all the available methods in list
L1 = [1, 'Banana', 'C', 'Orange', 5, 6]
print(L1)

# Use append to add at the end
L1.append(7)
print(L1)

# Use insert to add elements by defining its index value insert(index, item)
L1.insert(1, 'Apple')
print(L1)

# Use + and extent to combine two lists
L2 = [8,9,10]

L3 = L1 + L2
print(L3)

L1.extend(L2)
print(L1)

# Use remove(item) and pop(index) to eliminate the elements
L1.remove('C')
print(L1)

L1.pop(0)
print(L1)

# Use  del List_Name[start : end] - > delete to remove certain items
del L1[3 :]
print(L1)

# Use clear to remove all the elements from list
L2.clear()
print(L2)
