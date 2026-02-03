# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 6.15 Juggler sequence
# Date: October 4th 2023
#

import math
#imports math

epicsauce = int(input("Enter a positive integer: "))
print('')
num = epicsauce
numlist = []


while num != 1:
    numlist.append(num)
    if num % 2 == 0:
        num = int(math.sqrt(num))
    elif num % 2 != 0:
        num = int(num ** 1.5)
    
        
print(f'The Juggler sequence starting at {epicsauce} is: ')

iterations = 0
for i in numlist:
    print(f'{i}, ', end='')
    iterations += 1
print('1')
print(f'It took {iterations} iterations to reach 1')