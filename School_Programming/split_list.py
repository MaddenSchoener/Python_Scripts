# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Names: Madden Schoener
# Section: 527
# Assignment: 7 LAB: split_list
# Date: 04 13 2023

var = input('Enter numbers: ')
print('')
#takes input

epic_list = []
#defines list because it is epic
l = 0
numba = 0
for i in var:
    if i == ' ':
        epic_list.append(int(var[l:numba]))
        l = numba + 1
#finds the groups between spaces
    numba += 1
epic_list.append(int(var[l:numba]))
#makes list because it is epic



based = False
#It's Jover :( "it becomes true if sums are equal"

numba = 0
for i in epic_list:
    left = epic_list[:numba]
    left_sum = 0
    right = epic_list[numba:]
    right_sum = 0
    for l in left:
        left_sum += l
    for r in right:
        right_sum += r
    if left_sum == right_sum:
        based = True
        #Perfectly balanced as all things should be
        break
    numba += 1


if based == True:
#We are so back
    print(f'Left: {left}')
    print(f'Right: {right}')
    print(f'Both sum to {left_sum}')
else:
#Never lose Jope
    print("Cannot split evenly")
