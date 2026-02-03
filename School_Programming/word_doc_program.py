# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER, Nandika Sighn, Emily Yi, Andrew Burrus
# Section: 102
# Assignment: 5.3 Ten Year Risk
# Date: 23rd September 2023
#

from docx import Document
from docx.shared import Inches
document = Document()

import math


p = document.add_paragraph('A plain paragraph having some ')
p.add_run('bold').bold = True
p.add_run(' and some ')
p.add_run('italic.').italic = True



def pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med):
    ####################Male Age Group#####################


    if sex == "M":
        if p_hdl >= 60:
            point_hdl = -1
        elif 60 > p_hdl >= 50:
            point_hdl = 0
        elif 50 > p_hdl >= 40:
            point_hdl = 1
        elif 40 > p_hdl:
            point_hdl = 2

        if med == "Y":
            if p_sbp == 160:
                point_sbp = 3
            elif p_sbp == 140:
                point_sbp = 2
            elif p_sbp == 130:
                point_sbp = 2
            elif p_sbp == 121:
                point_sbp = 1
            elif p_sbp == 120:
                point_sbp = 0

        if med == "N":
            if p_sbp == 160:
                point_sbp = 2
            elif p_sbp == 140:
                point_sbp = 1
            elif p_sbp == 130:
                point_sbp = 1
            elif p_sbp == 121:
                point_sbp = 0
            elif p_sbp == 120:
                point_sbp = 0

        if p_age == 20:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 4
            elif p_cho == 200:
                point_cho = 7
            elif p_cho == 240:
                point_cho = 9
            elif p_cho == 280:
                point_cho = 11
            
            if smo == "Y":
                point_smo = 8
            elif smo == "N":
                point_smo = 0

            point_age = -9
            
        #age 20

        elif p_age == 35:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 4
            elif p_cho == 200:
                point_cho = 7
            elif p_cho == 240:
                point_cho = 9
            elif p_cho == 280:
                point_cho = 11
            
            if smo == "Y":
                point_smo = 8
            elif smo == "N":
                point_smo = 0

            point_age = -4
        #age 35

        elif p_age == 40:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 3
            elif p_cho == 200:
                point_cho = 5
            elif p_cho == 240:
                point_cho = 6
            elif p_cho == 280:
                point_cho = 8
            
            if smo == "Y":
                point_smo = 5
            elif smo == "N":
                point_smo = 0

            point_age = 0
        #age 40

        elif p_age == 45:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 3
            elif p_cho == 200:
                point_cho = 5
            elif p_cho == 240:
                point_cho = 6
            elif p_cho == 280:
                point_cho = 8
            
            if smo == "Y":
                point_smo = 5
            elif smo == "N":
                point_smo = 0
            
            point_age = 3
        #age 45

        elif p_age == 50:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 2
            elif p_cho == 200:
                point_cho = 3
            elif p_cho == 240:
                point_cho = 4
            elif p_cho == 280:
                point_cho = 5
            
            if smo == "Y":
                point_smo = 3
            elif smo == "N":
                point_smo = 0
            
            point_age = 6
        #age 50

        elif p_age == 55:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 2
            elif p_cho == 200:
                point_cho = 3
            elif p_cho == 240:
                point_cho = 4
            elif p_cho == 280:
                point_cho = 5
            
            if smo == "Y":
                point_smo = 3
            elif smo == "N":
                point_smo = 0
            
            point_age = 8
        #age 55

        elif p_age == 60:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 1
            elif p_cho == 200:
                point_cho = 1
            elif p_cho == 240:
                point_cho = 2
            elif p_cho == 280:
                point_cho = 3
            
            if smo == "Y":
                point_smo = 1
            elif smo == "N":
                point_smo = 0
            
            point_age = 10
        #age 60

        elif p_age == 65:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 1
            elif p_cho == 200:
                point_cho = 1
            elif p_cho == 240:
                point_cho = 2
            elif p_cho == 280:
                point_cho = 3
            
            if smo == "Y":
                point_smo = 1
            elif smo == "N":
                point_smo = 0
            
            point_age = 11
        #age 65

        elif p_age == 70:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 0
            elif p_cho == 200:
                point_cho = 0
            elif p_cho == 240:
                point_cho = 1
            elif p_cho == 280:
                point_cho = 1
            
            if smo == "Y":
                point_smo = 1
            elif smo == "N":
                point_smo = 0
            
            point_age = 12
        #age 70

        elif p_age == 79:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 0
            elif p_cho == 200:
                point_cho = 0
            elif p_cho == 240:
                point_cho = 1
            elif p_cho == 280:
                point_cho = 1
            
            if smo == "Y":
                point_smo = 1
            elif smo == "N":
                point_smo = 0
            
            point_age = 13
        #age 75


    ############################FEMALE AGE GROUP###########################


    if sex == "F":
        if p_hdl >= 60:
            point_hdl = -1
        elif 60 > p_hdl >= 50:
            point_hdl = 0
        elif 50 > p_hdl >= 40:
            point_hdl = 1
        elif 40 > p_hdl:
            point_hdl = 2

        if med == "Y":
            if p_sbp == 160:
                point_sbp = 6
            elif p_sbp == 140:
                point_sbp = 5
            elif p_sbp == 130:
                point_sbp = 4
            elif p_sbp == 121:
                point_sbp = 3
            elif p_sbp == 120:
                point_sbp = 0

        if med == "N":
            if p_sbp == 160:
                point_sbp = 4
            elif p_sbp == 140:
                point_sbp = 3
            elif p_sbp == 130:
                point_sbp = 2
            elif p_sbp == 121:
                point_sbp = 1
            elif p_sbp == 120:
                point_sbp = 0

        if p_age == 20:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 4
            elif p_cho == 200:
                point_cho = 8
            elif p_cho == 240:
                point_cho = 11
            elif p_cho == 280:
                point_cho = 13
            
            if smo == "Y":
                point_smo = 9
            elif smo == "N":
                point_smo = 0

            point_age = -7
        #age 20

        elif p_age == 35:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 4
            elif p_cho == 200:
                point_cho = 8
            elif p_cho == 240:
                point_cho = 11
            elif p_cho == 280:
                point_cho = 13
            
            if smo == "Y":
                point_smo = 9
            elif smo == "N":
                point_smo = 0

            point_age = -4
        #age 35

        elif p_age == 40:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 3
            elif p_cho == 200:
                point_cho = 6
            elif p_cho == 240:
                point_cho = 8
            elif p_cho == 280:
                point_cho = 10
            
            if smo == "Y":
                point_smo = 7
            elif smo == "N":
                point_smo = 0

            point_age = 0
        #age 40

        elif p_age == 45:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 3
            elif p_cho == 200:
                point_cho = 6
            elif p_cho == 240:
                point_cho = 8
            elif p_cho == 280:
                point_cho = 10
            
            if smo == "Y":
                point_smo = 7
            elif smo == "N":
                point_smo = 0
            
            point_age = 3
        #age 45

        elif p_age == 50:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 2
            elif p_cho == 200:
                point_cho = 4
            elif p_cho == 240:
                point_cho = 5
            elif p_cho == 280:
                point_cho = 7
            
            if smo == "Y":
                point_smo = 4
            elif smo == "N":
                point_smo = 0
            
            point_age = 6
        #age 50

        elif p_age == 55:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 2
            elif p_cho == 200:
                point_cho = 4
            elif p_cho == 240:
                point_cho = 5
            elif p_cho == 280:
                point_cho = 7
            
            if smo == "Y":
                point_smo = 4
            elif smo == "N":
                point_smo = 0
            
            point_age = 8
        #age 55

        elif p_age == 60:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 1
            elif p_cho == 200:
                point_cho = 2
            elif p_cho == 240:
                point_cho = 3
            elif p_cho == 280:
                point_cho = 4
            
            if smo == "Y":
                point_smo = 2
            elif smo == "N":
                point_smo = 0
            
            point_age = 10
        #age 60

        elif p_age == 65:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 1
            elif p_cho == 200:
                point_cho = 2
            elif p_cho == 240:
                point_cho = 3
            elif p_cho == 280:
                point_cho = 4
            
            if smo == "Y":
                point_smo = 2
            elif smo == "N":
                point_smo = 0
            
            point_age = 12
        #age 65

        elif p_age == 70:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 1
            elif p_cho == 200:
                point_cho = 1
            elif p_cho == 240:
                point_cho = 2
            elif p_cho == 280:
                point_cho = 2
            
            if smo == "Y":
                point_smo = 1
            elif smo == "N":
                point_smo = 0
            
            point_age = 14
        #age 70

        elif p_age == 79:
            if p_cho == 159:
                point_cho = 0
            elif p_cho == 160:
                point_cho = 1
            elif p_cho == 200:
                point_cho = 1
            elif p_cho == 240:
                point_cho = 2
            elif p_cho == 280:
                point_cho = 2
            
            if smo == "Y":
                point_smo = 1
            elif smo == "N":
                point_smo = 0
            
            point_age = 16
        #age 75

#########################END OF SORTING ALGORTHIM######################


    tot = point_age + point_cho + point_smo + point_hdl + point_sbp  #the holy grail calculation
#__________________________________________________________________

    out = "" #just to have an expected output variable to start with
#__________________________________________________________________

#for demographic Male, total points conversion into 
#expected output = out (which is the same as 10 Year Risk %)





    if sex == "M":
        if tot < 0: 
            out = "<1"

        elif 0 <= tot < 5:
            out = 1

        elif 5 <= tot <= 6:
            out = 2
        
        elif tot == 7: 
            out = 3
        
        elif tot == 8: 
            out = 4
        
        elif tot == 9: 
            out = 5

        elif tot == 10: 
            out = 6

        elif tot == 11:
            out = 8

        elif tot == 12:
            out = 10

        elif tot == 13:
            out = 12

        elif tot == 14: 
            out = 16

        elif tot == 15:
            out = 20

        elif tot == 16:
            out = 25

        elif tot >= 17: 
            out = ">30"

    #for demographic Female, total points conversion into 
    #expected output = out (which is the same as 10 Year Risk %)

    if sex == "F":
        if tot < 9: 
            out = "<1"
        elif 9 <= tot <= 12:
            out = 1

        elif 13 <= tot <= 14:
            out = 2

        elif tot == 15:
            out = 3

        elif tot == 16:
            out = 4

        elif tot == 17:
            out = 5

        elif tot == 18:
            out = 6
        
        elif tot == 19: 
            out = 8

        elif tot == 20:
            out = 11

        elif tot == 21:
            out = 14

        elif tot == 22:
            out = 17

        elif tot == 23:
            out = 22
        
        elif tot == 24:
            out = 27

        elif tot >= 25: 
            out = ">30"
    return out

#######################################end of sorting algorithm##################################


def patients():
    patient = []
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
                    out = pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                    patient.append(f'sex:{sex} age:{p_age} cho:{p_cho} smo:{smo} hdl:{p_hdl} sbp:{p_sbp} med:{med} out:{out}\n')
                    count += 1
                for i in sbp:
                    p_sbp = i
                    med = "N"
                    out = pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                    patient.append(f'sex:{sex} age:{p_age} cho:{p_cho} smo:{smo} hdl:{p_hdl} sbp:{p_sbp} med:{med} out:{out}\n')
                    count += 1
        for i in cho:
            p_cho = i
            smo = "N"
            for i in hdl:
                p_hdl = i
                for i in sbp:
                    p_sbp = i
                    med = "Y"
                    out = pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                    patient.append(f'sex:{sex} age:{p_age} cho:{p_cho} smo:{smo} hdl:{p_hdl} sbp:{p_sbp} med:{med} out:{out}\n')
                    count += 1
                for i in sbp:
                    p_sbp = i
                    med = "N"
                    out = pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                    patient.append(f'sex:{sex} age:{p_age} cho:{p_cho} smo:{smo} hdl:{p_hdl} sbp:{p_sbp} med:{med} out:{out}\n')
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
                    out = pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                    patient.append(f'sex:{sex} age:{p_age} cho:{p_cho} smo:{smo} hdl:{p_hdl} sbp:{p_sbp} med:{med} out:{out}\n')
                    count += 1
                for i in sbp:
                    p_sbp = i
                    med = "N"
                    out = pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                    patient.append(f'sex:{sex} age:{p_age} cho:{p_cho} smo:{smo} hdl:{p_hdl} sbp:{p_sbp} med:{med} out:{out}\n')
                    count += 1
        for i in cho:
            p_cho = i
            smo = "N"
            for i in hdl:
                p_hdl = i
                for i in sbp:
                    p_sbp = i
                    med = "Y"
                    out = pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                    patient.append(f'sex:{sex} age:{p_age} cho:{p_cho} smo:{smo} hdl:{p_hdl} sbp:{p_sbp} med:{med} out:{out}\n')
                    count += 1
                for i in sbp:
                    p_sbp = i
                    med = "N"
                    out = pointonius(sex, p_age, p_cho, smo, p_hdl, p_sbp, med)
                    patient.append(f'sex:{sex} age:{p_age} cho:{p_cho} smo:{smo} hdl:{p_hdl} sbp:{p_sbp} med:{med} out:{out}\n')
                    count += 1
    #print(f"The total number of different cases is {count}")
    return patient

#print(patients())
#document.add_paragraph(
#    patients()
#)

for i in patients():
    document.add_paragraph(i)
#    print(i)



document.save('C:\\Users\\madde\\OneDrive\\Documents\\stuffs\\Python Practice\\' + 'please_work.docx')
#C:\Users\madde\OneDrive\Documents\stuffs\Python Practice
