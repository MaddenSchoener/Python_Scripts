# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 4.15 Boolean expressions
# Date: 20th September 2023
#

import math
#it imports math

x = float(input("Enter the excess temperature: "))
#takes user input
print("")
#satisfies zybooks's input function thing
def m(y1, y0, x1, x0):
#defines M for the graph function at the points
    return math.log(y1 / y0) / math.log(x1 / x0)
    #uses the variables to find the value of m

if 1.3 <= x <= 5:
    y = round(1000 * ((x / 1.3) ** (m(7000, 1000, 5, 1.3))))
    print(f"The surface heat flux is approximately {y} W/m^2")
    #does the function for 1.3 to 5
elif 5 < x <= 30:
    y = round(7000 * ((x / 5) ** (m((1500000), 7000, 30, 5))))
    print(f"The surface heat flux is approximately {y} W/m^2")
    #does the function for 5 to 30
elif 30 < x <= 120:
    y = round(1500000 * ((x / 30) ** (m((25000), (1500000), 120, 30))))
    print(f"The surface heat flux is approximately {y} W/m^2")
    #does the function for 30 to 120
elif 120 < x <= 1200:
    y = round(25000 * ((x / 120) ** (m((1500000), (25000), 1200, 120))))
    print(f"The surface heat flux is approximately {y} W/m^2")
    #does the function for 120 to 1200
else:
    print("Surface heat flux is not available")
    #satisfies any abnormal inputs
#sorts the inputs by their group, and uses the input in it's respective function
