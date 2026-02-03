# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name:         Madden Schoener
# Section:      102-527
# Assignment:   11.12: LAB: Pixel painter
# Date:         15 11 2023
#
#
#ohh wow, such cool and helpful comments
file_name = input('Enter the filename: ')
output_file = open(f'{file_name[:-3]}txt', 'w')
character = input('Enter a character: ')
#ohh wow, such cool and helpful comments
with open(f'{file_name}', 'r') as myfile:
    number = myfile.read()

clean = ''
#ohh wow, such cool and helpful comments
for i in number:
    if i != '\n':
        clean += i
    if i == '\n':
        clean += ',' + '\n'
clean += ','

#ohh wow, such cool and helpful comments
#print(clean)

black_or_white_check = False
print_number = ''
#ohh wow, such cool and helpful comments
num_list = '0123456789'

#print(clean)

for i in clean:
    if i in num_list:
        print_number += i
    if i == ',':
        if black_or_white_check == True:
            for j in range(int(print_number)):#ohh wow, such cool and helpful comments
                output_file.write(f'{character}')
            black_or_white_check = False
        elif black_or_white_check == False:
            for j in range(int(print_number)):
                output_file.write(f' ')
            black_or_white_check = True
        print_number = ''
        continue
    if i == '\n':
        output_file.write('\n')
        black_or_white_check = False
        print_number = ''
        continue


#ohh wow, such cool and helpful comments
#ohh wow, such cool and helpful comments
output_file.close()
print(f'{file_name[:-3]}txt created!')