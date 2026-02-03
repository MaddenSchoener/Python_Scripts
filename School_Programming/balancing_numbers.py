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

epicsauce = int(input("Enter a value for n: "))
#takes intiger rom input
print('')
num = 1 + epicsauce
r = 1
#defindes starting inputs

addition = 0
balance = 0
#defines the balancing equations
d = 0
for i in range(1,epicsauce):
    addition += i
    d += 1
#creates the adition
#print(addition)

while addition > balance:
    balance += r + epicsauce
#    print(balance)
    r += 1
#creates the sum after
r -= 1
if addition == balance:
    print(f'{epicsauce} is a balancing number with r={r}')

elif addition != balance:
    print(f'{epicsauce} is not a balancing number')
#sorts to see if they balance or not
#print(addition)
#print(balance)
#print(r)
#print(d)