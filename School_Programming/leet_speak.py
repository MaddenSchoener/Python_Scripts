# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Names: Madden Schoener
# Section: 527
# Assignment: 7 LAB: leet_speak
# Date: 04 13 2023

leet_conversions = {'a':'4', 'e':'3', 'o':'0', 's':'5', 't':'7'}
#defines leet conversions

var = input('Enter some text: ')
print('')
#takes the input


leet_var = ''
#creates variable for the leet text

for i in var:
    if i in leet_conversions:
        leet_var += leet_conversions[i]
#checks to see if the character is a leet convertable, if so converts it and adds it to the leet string

    else:
        leet_var += i
#if the character is not a leet convertable, it is added to the leet string

print(f'In leet speak, "{var}" is: {leet_var}')