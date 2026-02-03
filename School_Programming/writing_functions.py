# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 3.18.1 LAB writing functions
# Date: 12th September 2023
#
import math
def triangle(sl):
    return 3**.5 / 4 * sl**2
def square(sl):
    return sl**2
def pentagon(sl):
    return .25 * (5 * (5 + 2 * 5 ** .5)) ** .5 * sl ** 2
def dodecagon(sl):
    return 3 * (2 + 3 ** .5) * sl ** 2

sl = float(input("Please enter the side length:"))
print('')
#takes input1
print("A triangle with side", f'{sl:.2f}', "has area", f'{triangle(sl):.3f}')
#triangle
print("A square with side", f'{sl:.2f}', "has area", f'{square(sl):.3f}')
#square
print("A pentagon with side", f'{sl:.2f}', "has area", f'{pentagon(sl):.3f}')
#pentagon
print("A dodecagon with side", f'{sl:.2f}', "has area", f'{dodecagon(sl):.3f}')
#dodecagon