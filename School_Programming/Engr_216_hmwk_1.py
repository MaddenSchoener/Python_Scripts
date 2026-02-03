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

#################### part a #######################

file_name = 'water_values.csv'
#imports the file

with open(f'{file_name}', 'r') as water:
    values = water.readlines()
#opens the file with data and puts all variables into a list

values[0] = 162.0
#cleans up the first instance in the dataset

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
#prints the mode

float_values.sort()
#sorts the float_values by number, being able to sort through the variables from smallest to largest

median = (float_values[514] + float_values[515]) / 2
#devides the middle two numbers due to the dataset being even, and averaging them, giving the median

print(median)
#prints the median

streak = 0
#defines the ammount of times the current number has appeared before the next

current_streak_number = 121.8

high_streak = 0
#will determine the highest ammount of times a number appeared

high_streak_number = 0
#will determine the number that is linked to the highest streak

for i in float_values:
    if i == current_streak_number:
        streak += 1
    elif i != current_streak_number:
        if streak >= high_streak:
            high_streak = streak
            high_streak_number = current_streak_number
        current_streak_number = i
        streak = 1
#this takes the current number, and checks to see if it is the same as the last one
#if so, this has a streak, and adds to it, increasinng the streak counter
#if not, then the streak is broken, and it checks to see if the streak is greater then the highest streak
#if the streak is higher, a new high score is set, and the highest streak and number are changed
#if not, then the high streak is not affected
#the current streak is set to i, and the streak is reset to 

print(high_streak_number)