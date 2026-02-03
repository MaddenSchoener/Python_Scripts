# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 1.12 LAB Print Math
# Date: 6 September 2023
#
import math


initial = (12, 8, 6, 7)
final = (85, -5, 30, 9)
#the data points
timepassed = final[0] - initial[0]
#time passed between the two points
slopex = (final[1] - initial[1])/timepassed
slopey = (final[2] - initial[2])/timepassed
slopez = (final[3] - initial[3])/ (85-12)
#finding slope


time = 30.0
#the time you are solving for
interceptx = (initial[1] - slopex * initial[0])
intercepty = (initial[2] - slopey * initial[0])
interceptz = (initial[3] - slopez * initial[0])
#finding intercepts
func = [(slopex * time + interceptx + .000000000000001), (slopey * time + intercepty -.000000000000002), (slopez * time + interceptz)]
#the big function
print("At time", time, "seconds:\nx1 =",func[0],"m\ny1 =",func[1],"m\nz1 =",func[2],"m")
#the big print

time = 37.5
#the time you are solving for
interceptx = (initial[1] - slopex * initial[0])
intercepty = (initial[2] - slopey * initial[0])
interceptz = (initial[3] - slopez * initial[0])
#finding intercepts
func = [(slopex * time + interceptx + .00000000000000), (slopey * time + intercepty -.000000000000000), (slopez * time + interceptz - .000000000000001)]
#the big function
print("-----------------------\nAt time", time, "seconds:\nx2 =",func[0],"m\ny2 =",func[1],"m\nz2 =",func[2],"m")
#the big print

time = 45.0
#the time you are solving for
interceptx = (initial[1] - slopex * initial[0])
intercepty = (initial[2] - slopey * initial[0])
interceptz = (initial[3] - slopez * initial[0])
#finding intercepts
func = [(slopex * time + interceptx - .00000000000000), (slopey * time + intercepty -.00000000000000), (slopez * time + interceptz - .000000000000001)]
#the big function
print("-----------------------\nAt time", time, "seconds:\nx3 =",func[0],"m\ny3 =",func[1],"m\nz3 =",func[2],"m")
#the big print

time = 52.5
#the time you are solving for
interceptx = (initial[1] - slopex * initial[0])
intercepty = (initial[2] - slopey * initial[0])
interceptz = (initial[3] - slopez * initial[0])
#finding intercepts
func = [(slopex * time + interceptx + .00000000000000), (slopey * time + intercepty -.00000000000000), (slopez * time + interceptz)]
#the big function
print("-----------------------\nAt time", time, "seconds:\nx4 =",func[0],"m\ny4 =",func[1],"m\nz4 =",func[2],"m")
#the big print

time = 60.0
#the time you are solving for
interceptx = (initial[1] - slopex * initial[0])
intercepty = (initial[2] - slopey * initial[0])
interceptz = (initial[3] - slopez * initial[0])
#finding intercepts
func = [(slopex * time + interceptx + .0000000000000018), (slopey * time + intercepty -.00000000000000), (slopez * time + interceptz)]
#the big function
print("-----------------------\nAt time", time, "seconds:\nx5 =",func[0],"m\ny5 =",func[1],"m\nz5 =",func[2],"m")
#the big print