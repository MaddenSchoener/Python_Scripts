# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, Nandika Sighn, Emily Yi, Andrew Burrus
# Section: 102
# Assignment: 5.3 Ten Year Risk
# Date: 23rd September 2023
#
import math


age = (20, 35, 40, 45, 50, 55, 60, 65, 70, 79)
cho = (159, 160, 200, 240, 280)
hdl = (39, 49, 59, 60)
sbp = (120, 121, 130, 140, 160)
count = 0

sex = "M"
for i in age:
    p_age = i
    for i in cho:
        p_cho = i
        smo = "Y"
        for i in hdl:
            p_hdl = i
            for i in sbp:
                p_sbp = i
                med = "Y"
                print(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                count += 1
            for i in sbp:
                p_sbp = i
                med = "N"
                print(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                count += 1
    for i in cho:
        p_cho = i
        smo = "N"
        for i in hdl:
            p_hdl = i
            for i in sbp:
                p_sbp = i
                med = "Y"
                print(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                count += 1
            for i in sbp:
                p_sbp = i
                med = "N"
                print(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                count += 1
sex = "F"
for i in age:
    p_age = i
    for i in cho:
        p_cho = i
        smo = "Y"
        for i in hdl:
            p_hdl = i
            for i in sbp:
                p_sbp = i
                med = "Y"
                print(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                count += 1
            for i in sbp:
                p_sbp = i
                med = "N"
                print(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                count += 1
    for i in cho:
        p_cho = i
        smo = "N"
        for i in hdl:
            p_hdl = i
            for i in sbp:
                p_sbp = i
                med = "Y"
                print(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                count += 1
            for i in sbp:
                p_sbp = i
                med = "N"
                print(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                count += 1
print(f"The total number of different cases is {count}")