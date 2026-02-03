# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 4.15 Boolean expressions
# Date: 20th September 2023
#

sl = float(input("Enter the side length in meters:"))
#takes side length
print("")

layers = int(input("Enter the number of layers: "))
#takes number of layers
print("")

triangle_area = (3 ** .5 / 4) * sl **2
#calculates the top surface area of one prism

area = 0
#defines area
layersbased = 0
sides = 0


for i in range(1, layers + 1):
    total_side_area = (i * (sl) ** 2) * 3
    top_area = (i ** 2) * triangle_area - (i-1) ** 2 * triangle_area
    area += total_side_area + top_area


print(f"You need {round(area, 2)} m^2 of gold foil to cover the pyramid")
#does the final print