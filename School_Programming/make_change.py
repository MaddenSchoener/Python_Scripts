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

pay = int(float(input("How much did you pay?")) * 100)
print("")
cost = int(float(input("How much did it cost?")) * 100)
print("")
#gets pay and cost in terms of x 100 so the computer won't have calculation issues

change = pay - cost
#finds cost

place = change % 10


print(f"You received ${change/100:.2f} in change. That is...")
#prints cost at accurate number by dividing by 100

quarter = int(change/100 // .25)
dime = int((change/100 - quarter * .25) // .1)
nickels = int((change/100 - (quarter /4 + dime/10)) // .05)
pennies = int((change/100 - (quarter /4 + dime/10 + nickels/20)) // .01)
#find numbers of coins



if abs(quarter) != 0:
    if abs(quarter) == 1:
        print(f'{quarter} quarter')
    else:
        print(f'{quarter} quarters')
    


if abs(dime) != 0:
    if abs(dime) == 1:
        print(f'{dime} dime')
    else:
        print(f'{dime} dimes')



if abs(nickels) != 0:
    if abs(nickels) == 1:
        print(f'{nickels} nickel')
    else:
        print(f'{nickels} nickels')



if abs(pennies) != 0:
    if abs(pennies) == 1:
        print(f'{pennies} penny')
    else:
        print(f'{pennies} pennies')
#prints the coins with acurate identifyer IE coin/coins