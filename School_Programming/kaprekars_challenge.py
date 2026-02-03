# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Names: Madden Schoener
# Section: 527
# Assignment: 7 LAB: kapreakars_constant
# Date: 04 13 2023

import math
import time

#var = input("Enter a four-digit integer: ")
#print('')
#takes input

def sort(var):
        epic_list = []
        sorted_list = []
        reverse_list = []
        for i in var:
            epic_list.append(int(i))


        sorted_list = sorted(epic_list)
        for i in sorted_list:
            reverse_list.insert(0, i)

        small = ''

        for i in sorted_list:
            small += f'{i}'

        big = ''
        for i in reverse_list:
            big += f'{i}'

        big = int(big)
        small = int(small)
        return big, small
#makes a function that turns the origional 4 digit string into a intiger, sorts the 4 digit numbers, subtracts them, and spits out intigers

def figure_it_out(var):
    if len(var) != 4:
        zeros = ''
        for i in range(4 - len(var)):
            zeros += '0'
        var = zeros + var
    return var
#handles the zeros in the program

#numbroni = figure_it_out(var)
#numbroni and var are not to be confused, var is the origional, numbroni is what is plugged into the function above

brungus = 0
#counts the iterations
for i in range(1,10000):
    numbroni = figure_it_out(f"{i}")
    if numbroni[0] != numbroni[1] or numbroni[1] != numbroni[2] or numbroni[2] != numbroni[3]:
        while numbroni != "6174":
            numbroni = figure_it_out(numbroni)
            #print(f'{int(numbroni)}', end=' > ')
            big, small = sort(numbroni)
            numbroni = f"{big - small}"
            brungus += 1
        #print("6174")
        #print(f"{var} reaches 6174 via Kaprekar's routine in {brungus} iterations")
        #runs the actual function
    else:
        brungus +=1
        #print(f"{var} > 0")
        #print(f"{var} reaches 0 via Kaprekar's routine in 1 iterations")


print(f"Kaprekar's routine takes {brungus} total iterations for all four-digit numbers")
#the big print