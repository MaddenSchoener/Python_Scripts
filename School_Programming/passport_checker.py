import numpy as np

with open('scanned_passports.txt', 'r') as myfile:
    number = myfile.readline()

print('readlines()')
print(number)

print(number)

#clean_number = []


'''
for i in number:
    clean_number += [(int(i.strip()))]

print(clean_number)
'''




#matrix = np.array(clean_number).reshape(100,100)
'''
print(matrix)

print(np.sum(matrix[0:5,85]))
print(np.average(matrix[4]))
print(np.sum(matrix[62,-5:]))
print(np.min(matrix[0]))
print(np.max(matrix[29]))
'''


