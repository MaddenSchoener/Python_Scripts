string = "MAMPP JSPPS AXLIE KKMIL SRSVG SHIXL MWWIQ IWXIV"
string = string.lower()

#cipher_magnitude = int(input("What is the magnitude of the shift?: "))
j = 0
while j <= 26:
    cipher_magnitude = j

    decoded = ""

    for i in string:
        temp = ord(i) + cipher_magnitude
        if temp > ord('z'):
            temp = temp - 26
        elif i == ' ':
            decoded += ' '
            continue
        decoded += chr(temp)

    print(decoded + " left " + str(26 - j) + " right " + str(j))
    j = j + 1