# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 3.16 LAB Print Math
# Date: 9th September 2023
#
import math

t1 = float(input("Enter time 1:"))
print("")
x1 = float(input("Enter the x position of the object at time 1:"))
print("")
y1 = float(input("Enter the y position of the object at time 1:"))
print("")
z1 = float(input("Enter the z position of the object at time 1:"))
print("")
#get inputs for first co-ordinate

t2 = float(input("Enter time 2:"))
print("")
x2 = float(input("Enter the x position of the object at time 2:"))
print("")
y2 = float(input("Enter the y position of the object at time 2:"))
print("")
z2 = float(input("Enter the z position of the object at time 2:"))
print("")
#get inputs for second co-ordinate

timegap = (t2 - t1)/4
#find space between three gaps in time

initial = (t1, x1, y1, z1)
final = (t2, x2, y2, z2)
#the data points

timepassed = final[0] - initial[0]
#time passed between the two points

slopex = (final[1] - initial[1])/timepassed
slopey = (final[2] - initial[2])/timepassed
slopez = (final[3] - initial[3])/timepassed
#finding slope

interceptx = (initial[1] - slopex * initial[0])
intercepty = (initial[2] - slopey * initial[0])
interceptz = (initial[3] - slopez * initial[0])
#finding intercepts

time = t1

while time <= t2:

    func = [(slopex * time + interceptx), (slopey * time + intercepty), (slopez * time + interceptz)]
    #the big function
    print("At time", f'{time:.2f}', "seconds the object is at",f'({func[0]:.3f},',f'{func[1]:.3f},',f'{func[2]:.3f})')
    #the big print
    time = time + timegap
#runs the calulations of all 3 positions while also solving for initial and final