# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, 
# Section: 102
# Assignment: 4.15 Boolean expressions
# Date: 20th September 2023
#
import math

a = input("True or false: ")

if a == "T" or a == "t" or a == "true" or a == "True":
    a = True
elif a == "f" or a == "F" or a == "False" or a == "false":
    a = False
else:
    print("error")

b = input("True or false: ")

if b == "T" or b == "t" or b == "true" or b == "True":
    b = True
elif b == "f" or b == "F" or b == "False" or b == "false":
    b = False
else:
    print("error")

c = input("True or false: ")

if c == "T" or c == "t" or c == "true" or c == "True":
    c = True
elif c == "f" or c == "F" or c == "False" or c == "false":
    c = False
else:
    print("error")

one = a and b and c

two = a or b or c

print("a and b and c:", one)
print("a or b or c:", two)

part_c1 = (a or b) and not(a and b)
#left side checs to make sure there is a true answer, because there cannot be two false,  and the right side checks to see if both are true, the only way they both agree is if the two are different
part_c2 = ((a or b or c) and (a and b and c)) or ((a or b or c) and not((a and b) or (b and c) or (a and c)))
#genuinely no Idea how I did part 2, I think I did the left side if all or true, and tried to do the right side if one was true

print("XOR:",part_c1)
print("Odd number:", part_c2)

bonus1 = (not(a and not(b)) or (not(c) and b)) or (not(b)) or (not(a) and b and not(c) or (a and not(b)))
bonus2 = (not((b or not(c)) and (not(a) or not(c)))) or (not(c or not(b and c))) or (a and not(c)) and (not(a) or (a and b and c) or (a and ((b and not(c)) or (not(b)))))
bonus3 = a
bonus4 = a


print(bonus1)
print(bonus2)