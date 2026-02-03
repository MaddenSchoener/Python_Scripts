# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, Nandika Sighn, Emily Yi, Andrew Burrus
# Section: 102
# Assignment: 4.15 Boolean expressions
# Date: 20th September 2023
#
import math


############ Part A ############

a = input("Enter True or False for a: ")

if a == "T" or a == "t" or a == "true" or a == "True":
    a = True
elif a == "f" or a == "F" or a == "False" or a == "false":
    a = False
else:
    print("error")

print("")

b = input("Enter True or False for b: ")

if b == "T" or b == "t" or b == "true" or b == "True":
    b = True
elif b == "f" or b == "F" or b == "False" or b == "false":
    b = False
else:
    print("error")

print("")
c = input("Enter True or False for c: ")

if c == "T" or c == "t" or c == "true" or c == "True":
    c = True
elif c == "f" or c == "F" or c == "False" or c == "false":
    c = False
else:
    print("error")

print("")

############ Part B ############
one = a and b and c

two = a or b or c

print("a and b and c:", one)
print("a or b or c:", two)

############ Part C ############

part_c1 = (a or b) and not(a and b)
#left side checs to make sure there is a true answer, because there cannot be two false,  and the right side checks to see if both are true, the only way they both agree is if the two are different
part_c2 = ((a or b or c) and (a and b and c)) or ((a or b or c) and not((a and b) or (b and c) or (a and c)))
#genuinely no Idea how I did part 2, I think I did the left side if all or true, and tried to do the right side if one was true

print("XOR:",part_c1)
print("Odd number:", part_c2)


############ Part D ############
bonus1 = (not(a and not(b)) or (not(c) and b)) and (not(b)) or (not(a) and b and not(c)) or (a and not(b))
bonus2 = (not((b or not(c)) and (not(a) or not(c)))) or (not(c or not(b and c))) or (a and not(c)) and (not(a) or (a and b and c) or (a and ((b and not(c)) or (not(b)))))
bonus1a = bool(((not a) and b) or (a and (not b)))
bonus3a = bool((a or ((not b) and c)))
#bonus functions
print("Complex 1:", bonus1)
print("Complex 2:", bonus2)
print("Simple 1:", bonus1a)
print("Simple 2:", bonus1a)
