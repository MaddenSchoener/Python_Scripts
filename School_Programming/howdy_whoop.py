# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 6.13 Howdy Whoop
# Date: 4th October 2023
#

import math

int1 = int(input("Enter an integer: "))
print("")
int2 = int(input("Enter another integer: "))
print("")
#gets the two inputs

for i in range(1, 101):
    #starts the loop for testing the
    if i % int1 != 0 and i % int2 != 0:
        print(i)


    if i % int1 == 0 or i % int2 == 0:
        if i % int1 == 0 and i % int2 == 0:
            print("Howdy Whoop")
        elif i % int1 == 0:
            print("Howdy")
            #takes the int1 goals
        elif i % int2 == 0:
            print("Whoop")
            #takes the int2 goals
        