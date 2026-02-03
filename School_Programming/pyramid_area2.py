# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, Emily Yi, Andrew Burruss, Nandika Singh
# Section: 102 
# Assignment: 6.12 Pyramid Area 2
# Date: 20th September 2023
#

sl = float(input("Enter the side length in meters:"))
print("")
layers = float(input("Enter the number of layers: "))
print("")
#takes inputs

triangle_area = (3 ** .5 / 4) * sl **2

side_area = ((sl) ** 2) * 3
#individual areas for the top triangle and side area

top_area = (layers ** 2) * triangle_area
#Total top area

layers_added = layers * (layers + 1) / 2
#Total layers added

total_side_area = layers_added * (sl) ** 2 * 3
#Total Side layera

area = top_area + total_side_area
#Total Area

print(f"You need {round(area, 2)} m^2 of gold foil to cover the pyramid")
#The big print