# Dictionary : Similar to set. But it have key-value pair, allow duplicates & immutable

D = {
    'Name' : 'vicky',
    'Age' : 20,
    'Dept' : 'CSE',
    'CGPA' : 8.5
}

print(D)
print(type(D))
print(D['Name'])

# get : used to get the particular value
print(D.get('Age'))

# Keys : used to find all the key available in the dictionary
print(D.keys())

# Values : used to find all the values available in the dictionary
print(D.values())

# Items : used to find all the key-value pairs (in the tuple format) available in the dictionary
print(D.items())
