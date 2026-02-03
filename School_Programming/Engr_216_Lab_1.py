# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Names:    MADDEN SCHOENER
#           NANDIKA SINGH
#           EMILY YI
#           ANDREW BURRUS
#
# Section: 527
# Assignment: ASCII_CLOCK 8.10
# Date: 10/25/2023
#

#user input
#get user input for time, clock-type, and character
time = input('Enter the time: ')

clock_type = input('Choose the clock type (12 or 24): ')


prefered_character = input('Enter your preferred character: ')


#string of possible characters user can choose from for variable character
choices = 'abcdeghkmnopqrsuvwxyz@$&*='

#if user gives invalid input for character
while True:
    if (prefered_character != "") and (prefered_character not in choices):
        prefered_character = input('Character not permitted! Try again: ') #keep asking for character input
        
    else:
        print('')
        break


#final time variable
final_time = time

#converting the time from 24 hr (0:00 - 24:00) to 12 hr if user desires
if clock_type == '12':
    if (len(time) == 4) and (int(time[0]) == 0):
        #convert 0:XX to 12:XX and AM
        final_time = '12' + time[1:] + 'AM'

    elif (len(time) == 4) and (int(time[0]) > 0):
        #convert 1:XX through 9:XX to AM
        if time[0] == '1':
            final_time = '1' + time[1:] + 'AM'
        if time[0] == '2':
            final_time = '2' + time[1:] + 'AM'
        if time[0] == '3':
            final_time = '3' + time[1:] + 'AM'
        if time[0] == '4':
            final_time = '4' + time[1:] + 'AM'
        if time[0] == '5':
            final_time = '5' + time[1:] + 'AM'
        if time[0] == '6':
            final_time = '6' + time[1:] + 'AM'
        if time[0] == '7':
            final_time = '7' + time[1:] + 'AM'
        if time[0] == '8':
            final_time = '8' + time[1:] + 'AM'
        if time[0] == '9':
            final_time = '9' + time[1:] + 'AM'

    elif (len(time) == 5) and (12 > int(time[0:2]) > 9):
        #convert 10:XX through 12:XX to AM
        if time[0:2] == '10':
            final_time = '10' + time[1:] + 'AM'
        elif time[0:2] == '11':
            final_time = '11' + time[1:] + 'AM'

    elif (len(time) == 5) and (int(time[0:2]) >= 12):
        #convert 13:XX through 24:xx to 1:XX through 12:XX and PM
        if time[0:2] == '13':
            final_time = " 1" + time[2:] + 'PM'
        elif time[0:2] == '12':
            final_time = '12' + time[2:] + 'PM'
        elif time[0:2] == '14':
            final_time = " 2" + time[2:] + 'PM'
        elif time[0:2] == '15':
            final_time = " 3" + time[2:] + 'PM'
        elif time[0:2] == '16':
            final_time = " 4" + time[2:] + 'PM'
        elif time[0:2] == '17':
            final_time = " 5" + time[2:] + 'PM'
        elif time[0:2] == '18':
            final_time = " 6" + time[2:] + 'PM'
        elif time[0:2] == '19':
            final_time = " 7" + time[2:] + 'PM'
        elif time[0:2] == '20':
            final_time = " 8" + time[2:] + 'PM'
        elif time[0:2] == '21':
            final_time = " 9" + time[2:] + 'PM'
        elif time[0:2] == '22':
            final_time = "10" + time[2:] + 'PM'
        elif time[0:2] == '23':
            final_time = "11" + time[2:] + 'PM'
        elif time[0:2] == '24':
            final_time = "12" + time[2:] + 'AM'


line_1 = ''
line_2 = ''
line_3 = ''
line_4 = ''
line_5 = ''
number_list = [line_1, line_2, line_3, line_4, line_5]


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


def five(number_list):

    number_list[0] += '555 '
    number_list[1] += '5   '
    number_list[2] += '555 '
    number_list[3] += '  5 '
    number_list[4] += '555 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('5',f'{prefered_character}')

def six(number_list):

    number_list[0] += '666 '
    number_list[1] += '6   '
    number_list[2] += '666 '
    number_list[3] += '6 6 '
    number_list[4] += '666 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('6',f'{prefered_character}')


def seven(number_list):

    number_list[0] += '777 '
    number_list[1] += '  7 '
    number_list[2] += '  7 '
    number_list[3] += '  7 '
    number_list[4] += '  7 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('7',f'{prefered_character}')

def eight(number_list):

    number_list[0] += '888 '
    number_list[1] += '8 8 '
    number_list[2] += '888 '
    number_list[3] += '8 8 '
    number_list[4] += '888 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('8',f'{prefered_character}')



def nine(number_list):

    number_list[0] += '999 '
    number_list[1] += '9 9 '
    number_list[2] += '999 '
    number_list[3] += '  9 '
    number_list[4] += '999 '
    if prefered_character != '':
        for i in range(len(number_list)):
            number_list[i] = number_list[i].replace('9',f'{prefered_character}')

def colon(number_list):

  number_list[0] += '  '
  number_list[1] += ': '
  number_list[2] += '  '
  number_list[3] += ': '
  number_list[4] += '  '

def am(number_list):

  number_list[0] += ' A  M   M'
  number_list[1] += 'A A MM MM'
  number_list[2] += 'AAA M M M'
  number_list[3] += 'A A M   M'
  number_list[4] += 'A A M   M'

def pm(number_list):

  number_list[0] += 'PPP M   M'
  number_list[1] += 'P P MM MM'
  number_list[2] += 'PPP M M M'
  number_list[3] += 'P   M   M'
  number_list[4] += 'P   M   M'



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

if final_time[-2:] == 'AM':
    am(number_list)
if final_time[-2:] == 'PM':
    pm(number_list)

if clock_type == '24':
    for i in range(len(number_list)):
        number_list[i] = number_list[i][:-1]

for i in range(len(number_list)):
    print(number_list[i])
