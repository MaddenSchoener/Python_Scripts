# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Team Names: Nandika Singh, Emily Yi, Andrew Burress
# Section: 102
# Assignment: 1.12 LAB Print Math
# Date: 5th September 2023
#

import math

first = (10, 2027)
second = (55, 23027)

slope = (second[1]-first[1]) / (second[0]-first[0])

time = 25
func = slope * time - 2639.666666666667
#part 1 function

print("Part 1:\nFor t = 25 minutes, the position p =", func, "kilometers")

path = 2 * math.pi * 6745

time = 300
func = (slope * time - 2639.666666666667) % path
#part 2 function

print("Part 2:\nFor t = 300 minutes, the position p =", func, "kilometers")