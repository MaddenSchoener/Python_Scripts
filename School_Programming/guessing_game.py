# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Name:         Madden Schoener
# Section:      YOUR SECTION NUMBER
# Assignment:   Guessing_games
# Date:         11/8/2023

def num_check(brungus):
        if brungus > 27:
            return 1
        if brungus == 27:
            return 0
        if brungus < 27:
            return -1
#determines high or low

def answer_return(number, loops):
    if number == 1:
        print('Too high!')
        print('')
    if number == 0:
        print(f"You guessed it! It took you {loops} guesses.")
        print('')
    if number == -1:
        print('Too low!')
        print('')
#it prints high or low

num = 0
print("Guess the secret number! Hint: it's an integer between 1 and 100...")

user_input = 0

while user_input != 27:
    #da big while loop, goes through main
    bruh = False
    user_input = input("What is your guess? ")
    print('')
    while bruh == False:
        try:
            user_input = int(user_input)
            brand = True
        except ValueError:
            brand = False
        if brand == False:
            user_input = input('Bad input! Try again: ')
            print('')
        else:
            break


    num += 1
    #keeps track of loops

    epicsauce = num_check(user_input)
    answer_return(epicsauce, num)
    #runs final functions