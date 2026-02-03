# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, 
# Section: 102
# Assignment: 4.16 Largest Number
# Date: 20th September 2023
#
import math


num1 = float(input("Enter number 1: "))
print("")
num2 = float(input("Enter number 2: "))
print("")
num3 = float(input("Enter number 3: "))
print("")
#getting inputs

if num1 > num2:
    if num1 > num3:
        large = num1
    else:
        large = num3
#sorts if num1 is biggest
elif num2 > num1:
    if num2 > num3:
        large = num2
    else:
        large = num3
#sorts if num2 is biggest
else:
    large = num3
#if num1 and num 2 arent the biggest, then num3 is

print("The largest number is",large)
#prints the function