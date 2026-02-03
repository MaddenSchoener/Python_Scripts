# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 1.12 LAB Print Math
# Date: 29th August 2023
#
import math


#the topic
print("This shows the evaluation of sin(x-1)/(x-1) evaluated close to x=1")

print("My guess is that it will be 0\n")

#setting x = 8
x=1
y=1
z=8

while z != 0:

    x = (x/10)
    y = 1+x
    #creating the 1.1 to 1.00000001 range


    print(math.sin(y-1)/(y-1))
    #function
    
    z = z-1
    #ammount of times the loop will be done

print("\nMy guess was pretty close")

    
