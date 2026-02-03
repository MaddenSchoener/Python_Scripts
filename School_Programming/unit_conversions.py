# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Team Names: Nandika Singh, Emily Yi, Andrew Burress
# Section: 102
# Assignment: 3.15 LAB Print Math
# Date: 9th September 2023
#

import math

var = float(input("Please enter the quantity to be converted:\n"))
#the input from the user

def var_newtons():
    print(f'{var:.2f}', "pounds force is equivalent to", f'{var * 4.44822:.2f}', "Newtons")

def var_m2f():
    print(f'{var:.2f}', "meters is equivalent to", f'{var * 3.28084:.2f}', "feet")

def var_kpsc():
    print(f'{var:.2f}', "atmospheres is equivalent to", f'{var * 101.325:.2f}', "kilopascals")

def var_btu():
    print(f'{var:.2f}', "watts is equivalent to", f'{var * 3.412141633:.2f}', "BTU per hour")

def var_galpermin():
    print(f'{var:.2f}', "liters per second is equivalent to", f'{var * 15.85032314:.2f}', "US gallons per minute")

def var_fahrenheit():
    print(f'{var:.2f}', "degrees Celsius is equivalent to", f'{var * (9/5) + 32:.2f}', "degrees Fahrenheit")
#all of the unit conversions defined as seperate functions
#each function translates the input to the desired unit
#each function then prints said answer in the format required


var_newtons()
var_m2f()
var_kpsc()
var_btu()
var_galpermin()
var_fahrenheit()
#all of the functions being called