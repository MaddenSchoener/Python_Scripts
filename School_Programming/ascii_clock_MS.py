# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Names:    MADDEN SCHOENER
#
# Section: 527
# Assignment: ASCII_CLOCK 8.10
# Date: 10/25/2023
#


#I debugged for zybooks
while True:
    if (prefered_character != "") and (prefered_character not in choices):
        prefered_character = input('Character not permitted! Try again: ') #keep asking for character input
        
    else:
        print('')
        break


#created the line variables for the final output
line_1 = ''
line_2 = ''
line_3 = ''
line_4 = ''
line_5 = ''
#makes list for the lines, akin to a matrix
number_list = [line_1, line_2, line_3, line_4, line_5]

#the functions below add the variables to the 5 strings in the final output
def zero(number_list):

    number_list[0] += '000 '
    number_list[1] += '0 0 '
    number_list[2] += '0 0 '
    number_list[3] += '0 0 '
    number_list[4] += '000 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('0',f'{prefered_character}')

def one(number_list):

    number_list[0] += ' 1  '
    number_list[1] += '11  '
    number_list[2] += ' 1  '
    number_list[3] += ' 1  '
    number_list[4] += '111 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('1',f'{prefered_character}')

def two(number_list):

    number_list[0] += '222 '
    number_list[1] += '  2 '
    number_list[2] += '222 '
    number_list[3] += '2   '
    number_list[4] += '222 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('2',f'{prefered_character}')

def three(number_list):

    number_list[0] += '333 '
    number_list[1] += '  3 '
    number_list[2] += '333 '
    number_list[3] += '  3 '
    number_list[4] += '333 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('3',f'{prefered_character}')

def four(number_list):

    number_list[0] += '4 4 '
    number_list[1] += '4 4 '
    number_list[2] += '444 '
    number_list[3] += '  4 '
    number_list[4] += '  4 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('4',f'{prefered_character}')


def am(number_list):

  number_list[0] += ' A  M   M'
  number_list[1] += 'A A MM MM'
  number_list[2] += 'AAA M M M'
  number_list[3] += 'A A M   M'
  number_list[4] += 'A A M   M'


#goes through and sorts the final time and uses Nandika's sorting script to use the correct time and output
for i in final_time:
    if i == '0':
        zero(number_list)
    elif i == '1':
        one(number_list)
    elif i == '2':
        two(number_list)
    elif i == '3':
        three(number_list)
    elif i == '4':
        four(number_list)
    elif i == '5':
        five(number_list)
    elif i == '6':
        six(number_list)
    elif i == '7':
        seven(number_list)
    elif i == '8':
        eight(number_list)
    elif i == '9':
        nine(number_list)
    elif i == ':':
        colon(number_list)


#adds the AM, PM if it is a 12 hour script
if final_time[-2:] == 'AM':
    am(number_list)
if final_time[-2:] == 'PM':
    pm(number_list)

#gets rid of whitespace for 24 hour clock
if clock_type == '24':
    for i in range(len(number_list)):
        number_list[i] = number_list[i][:-1]

#goes through prints the individual lines
for i in range(len(number_list)):
    print(number_list[i])
