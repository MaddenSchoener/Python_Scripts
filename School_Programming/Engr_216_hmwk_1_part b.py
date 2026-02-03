# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name:    MADDEN SCHOENER
# UIN:     733006688
# Section: Engr 216-530
# Assignment: Lab 1
# Date: 1/27/2024
#

import math as math
#imports math

import time as time
#for troubleshooting

#################### part d #######################

file_name = 'compressive_strength.csv'
#imports the file

with open(f'{file_name}', 'r') as strength:
    values = strength.readlines()
#opens the file with data and puts all variables into a list



values[0] = '79.99 '
#cleans up the first instance in the dataset, was glitched, not sure why

float_values = []
for i in values:
    float_values.append(float(i))
#defines a new list, converting the string form variable: values, into float form

num_of_var = 1030
#defines the number of instances in the dataset

total = 0
#defines what will become the sum total of all values

for i in values:
    total += float(i)
#goes through every instance in the dataset and adds them to the total variable

mean = total / num_of_var
#devides the sum total by the number of variables and defines the mode

print(mean)
print("mean")
#prints mean: 35.81796116504851


float_values.sort()
#sorts the float_values by number, being able to sort through the variables from smallest to largest



total_variance = 0

for i in float_values:
    total_variance += (i - mean) ** 2
#gets every instance, subtracts the mean from it, then squares the total

variance = total_variance / 1030
#for a population, you use total number of instances, due to this being the full populaiton of what is being studied, I will not treat it as a sample


standard_deviation = math.sqrt(variance)
#square roots the variance, giving standard deviation

standard_error = standard_deviation / (math.sqrt(1030))
#devides standard_deviation by the sqrt of the population, giving standard error

print(standard_error)
print("standard error")
#prints standard error: 0.5202789219087857