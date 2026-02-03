# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, 
# Section: 102
# Assignment: 4.13 LAB Make change-Team
# Date: 20th September 2023
#
import math

pay = float(input("How much did you pay?"))
print("")
cost = float(input("How much did it cost?"))
print("")

change = pay - cost
print(f"You recieved ${change} in change. That is...")

quarter = change // .25
dime = (change - quarter * .25) // .1
pennies = (change - quarter * .25 - dime * .1) // .01

print(f'{quarter} quarters')
print(change - quarter * .25 - dime * .1)
print(f'{dime} dimes')
print(f'{pennies} pennies')
#shadow wizard money gang