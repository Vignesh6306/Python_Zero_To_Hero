# How to use Looping through Dictionary

D = {
    'A' : 10,
    'B' : 20,
    'C' : 30,
    'D' : 40,
    'E' : 50
}

# It gives only the value from the dictionary
for x in D:
    print(D[x])

# It gives only the keys from the dictionary
for x in D.keys():
    print(x)

# It gives only the value from the dictionary
for x in D.values():
    print(x)

# It gives all the Key-value pair from the dictionary
for x in D.items():
    print(x)

# How to call the key-value pair from the dictionary
for key, value in D.items():
    print('Key = ', key, 'Value = ', value)

