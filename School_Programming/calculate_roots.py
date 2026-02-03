# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, 
# Section: 102
# Assignment: 4.19 calculate roots
# Date: 20th September 2023
#
import math

a = int(input("Please enter the coefficient A:"))
print("")
b = int(input("Please enter the coefficient B:"))
print("")
c = int(input("Please enter the coefficient C:"))
print("")
#takes inputs





if a == 0 and b == 0:
    string = "You entered an invalid combination of coefficients!"
elif a == 0:
    quad = -c/b
    string = f"The root is x = {quad}"
else:
    answerpos = (-b + math.sqrt(abs(b**2 - 4 * a * c)))/(2 * a)

    answerneg = (-b - math.sqrt(abs(b**2 - 4 * a * c)))/(2 * a)

    if answerpos == answerneg:
        string = f"The root is x = {answerpos}"
    elif (b**2 - 4 * a * c) < 0:
        string = f"The roots are x = {answerpos - 1} + 1.0i and x = {answerneg + 1} - 1.0i"
    else:
        string = f"The roots are x = {answerpos} and x = {answerneg}"

print(string)