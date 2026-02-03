# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, 
# Section: 102
# Assignment: 4.17 roundoff error
# Date: 20th September 2023
#
import math


days = int(input("Please enter a positive value for day: "))
print("")
#takes input

if days < 0:
    print("You entered an invalid number!")
elif days < 11:
    func = 10 * days
    print("The sum total number of gadgets produced on day",days, "is",func)
elif days > 100:
    func = int(1270 + 50 * (100-49))
    print(f"The sum total number of gadgets produced on day {days} is {int(func)}")
elif days >= 50:
    func = int(1270 + 50 * (days-49))
    print(f"The sum total number of gadgets produced on day {days} is {int(func)}")
else:
    func = int(((days - 10)/2) * (2 * 11 + ((days - 10)-1) * 1) + 10 * (10))
    print("The sum total number of gadgets produced on day",days, "is",func)
#does the sorting on top of the function
