
# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name:         Madden Schoener
# Section:      102-527
# Assignment:   Activity #1: Barcode checker – individual
# Date:         15 11 2023
#
#

file_name = input('Enter the name of the file: ')
output_file = open('valid_barcodes.txt', 'w')

with open(f'{file_name}', 'r') as myfile:
    number = myfile.readlines()




valid_barcodes = 0

for i in number:
    clean_number = ((i.strip()))

    #print(clean_number)
    #print(clean_number)

    if len(clean_number) == 13:

        first_half = 0
        second_half = 0
        butt = int(clean_number[12])
        for i in range(12):

            #print(f'This is i value at {i} ', end = '')
            if i % 2 == 0 and i != 12:
                first_half += int(clean_number[i])
                #print(clean_number[i])
            if i % 2 == 1:
                second_half += int(clean_number[i])
                #print(clean_number[i])
        #print(first_half)
        #print(second_half)
        valid_test = 10 - ((3 * second_half) + first_half) % 10
        #print(valid_test)
        #print(butt)
        if valid_test == butt:
            valid_barcodes += 1
            output_file.write(f'{clean_number}\n')
    


print(f'There are {valid_barcodes} valid barcodes')

output_file.close()



