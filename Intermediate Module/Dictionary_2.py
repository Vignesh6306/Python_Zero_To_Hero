# How to convert a List to Dictionary
import ast

# Type -1 : with using dict()
L = [('Name', 'Nolan'), ('Age', 20), ('Dept', 'CSE')]
D = dict(L)
print(D)

# Type -2 : with using zip(keys, values)
L1 = ['Name', 'Age', 'Dept']
L2 = ['Erick', 21, 'ECE']
D1 = dict(zip(L1,L2))
print(D1)

# How to convert string to dictionary
S = "{'Name' : 'Nick', 'Age' : 20}"
D2 = ast.literal_eval(S)
print(D2)

# How to update an exiting item and add a new item
Dictionary = {
    'Name' : 'Jack',
    'Age' : 20,
    'Dept' : 'CSE'
}
print(Dictionary)

# To add and update a value Type -1 -> Like list
Dictionary['Name'] = 'Vicky'
print(Dictionary)

Dictionary['Place'] = 'Chennai'
print(Dictionary)

# To add and update a value Type -1 -> with update
Dictionary.update({'Age' : 21})
print(Dictionary)

Dictionary.update({'CGPA' : 8.5})
print(Dictionary)

# pop(item) -> To remove the key-value from dictionary
Dictionary.pop('CGPA')
print(Dictionary)

# clear() -> to empty the dictionary
Dictionary.clear()
print(Dictionary)



