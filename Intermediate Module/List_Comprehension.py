Name = ['Lucia', 'Ethan', 'Nolan', 'Anne', 'Derick']
Filtered_Names = []

for x in Name:
    if 'a' in x:
        Filtered_Names.append(x)

print(Filtered_Names)

# Instead of writing multiples lines List comprehension enables to reduce the code lines

Name_1 = ['Vector', 'Rachael', 'Ryan', 'Nile']
Filter_e = [y for y in Name_1 if 'e' in y]
print(Filter_e)

# Example -2

Matrix = []

for i in range(5):
    Matrix.append([])
    for j in range(5):
        Matrix[i].append(j)

print(Matrix)

# Using List comprehension

Matrix_2 = [[A for A in range(5)] for B in range(5)]
print(Matrix_2)