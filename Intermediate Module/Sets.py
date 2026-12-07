# Set : Un-Ordered, Unchangeable(Immutable) and unique value(Does not allow duplicates)

s1 = {'Apple', 'Banana', 'Cucumber'}

# add -> use to add the items in set using add()
s1.add('Orange')
print(s1)

# update : It acts like extend. Which combine 2 sets by update()
s2 = {10,20,30}
s1.update(s2)
print(s1)

# discard & remove : Use to remove an item from set. But discard() does not throw any error if item not present in the set
s1.discard(100)
print(s1)

s1.remove('Cucumber')
print(s1)

# Pop : used to remove the first item from the set
print(s2)
s2.pop()
print(s2)

# clear : used to empty the items in the set
s2.clear()
print(s2)

# How to use Union, Intersection, Symmetric difference and - -> Subtract method

set1 = {'A', 'B', 'C', 'D'}
set2 = {'C', 'D', 'E', 'F'}

# Union -> used to combine the 2 sets
set = set1.union(set2)
print(set)

# Intersection -> used to pick the common items from the 2 sets
set = set1.intersection(set2)
print(set)

# Symmetric difference -> used to pick the unique items from the 2 sets
set = set1.symmetric_difference(set2)
print(set)

# subtract method (-) -> used to separate the unique items in the set
set3 = set1 - set2
print(set3)