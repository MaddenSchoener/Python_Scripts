# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Madden Schoener
# Section: 527
# Assignment: 12.14 LAB: pretty plot
# Date: 11 25 2023

import numpy
import matplotlib.pyplot as matplotlib


the_matrix_tm = numpy.array([[1.02, 0.095], [-0.095, 1.02]])
the_point = numpy.array([0, 1])


x_cords = []
y_cords = []



for i in range(250):
    the_point = numpy.dot(the_matrix_tm,the_point)
    x_cords.append(the_point[0])
    y_cords.append(the_point[1])

#print(the_point)


matplotlib.plot(x_cords, y_cords)
matplotlib.title('The Golden Rotation')
#oh my goodness it's the golden rotation
matplotlib.xlabel('x')
matplotlib.ylabel('y')
matplotlib.show()
