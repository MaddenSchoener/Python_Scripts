# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Names: Madden Schoener
# Section: 527
# Assignment: 7 LAB: pig_latin
# Date: 04 13 2023

vowels = ['A', 'E', 'I', 'O', 'U', 'Y', 'a', 'e', 'i', 'o', 'u', 'y']
constants = ['B', 'C', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'V', 'W', 'X', 'Z', 'b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'z']
#makes lists for the different values of letters


var = input('Enter word(s) to convert to Pig Latin: ')
print('')
#takes input

piglatin_var = ''
#definese the variable for the pig latin version I use int he for loop later

character_number = 0
space_position = []
first_character = [0]
for i in var:
    if i == ' ':
        space_position.append(character_number)
        first_character.append(character_number + 1)
    character_number += 1
space_position.append(character_number)
#detects the postions of starting characters and the spaces
#print(space_position)


constants_streak = True
#used to detect constant streaks
numba = 0
#defines the number of loop we are on
pl_vr = ''
#creates the bit to add to the end
for i in var:
            if numba in first_character:
                if i in constants:
                    pl_vr = f'{i}'
                    constants_numba = numba
                    constants_streak = False
                    numba += 1
                    continue
                if i in vowels:
                    pl_vr = f'yay '
                    piglatin_var += i
#this checks if the letter is the first character of the word, 
#if so it creates the propper ending to the word, 
# and if the letter is a vowel it adds it to the piglatin_var variable


            elif i in constants and constants_streak == False:
                 pl_vr += f'{i}'
#cotinues any constants streaks

            elif not(constants_streak):
                if i in vowels:
                    pl_vr += 'ay'
                    constants_streak = True
                    piglatin_var += i
#breaks any constants streaks if there is a vowel

            else:
                  piglatin_var += i
#adds the letter if there are no special conditions

            if numba + 1 in space_position:

                piglatin_var += pl_vr
#adds the ending of the word

            numba += 1



        

print(f'In Pig Latin, \"{var}\" is: {piglatin_var}')
#the big print