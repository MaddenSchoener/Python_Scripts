number_one = int(input("Enter the first number: "))
number_two = int(input("Enter the second number: "))


remainder = -1 #this will track the remainder
dividend = number_one #this is the bigger number on the left of the equal sign
divisor = number_two #this is the smaller number on the right of the equal sign

if number_one < number_two: #this is making sure the numbers get assigned to the right spaces
    dividend = number_one
    divisor = number_two
elif number_one == number_two:
    print("Enter numbers of different magnitude")
    quit




while remainder != 0:
    remainder = dividend % divisor
    print(f"{dividend} = {divisor} * {int(dividend / divisor)} + {remainder}")
    dividend = divisor
    divisor = remainder