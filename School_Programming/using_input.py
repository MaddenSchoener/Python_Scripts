# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name: MADDEN SCHOENER
# Section: 102
# Assignment: 3.17 LAB Print Math
# Date: 12th September 2023
#
import math

print("This program calculates the applied force given mass and acceleration")
mass = float(input("Please enter the mass (kg):"))
print('')
acceleration = float(input("Please enter the acceleration (m/s^2):"))
print('')
force = mass * acceleration
#force equation
print("Force is", f'{force:.1f}', "N")\

print("This program calculates the wavelength given distance and angle")
distance = float(input("Please enter the distance (nm):"))
print('')
degrees = float(input("Please enter the angle (degrees):"))
print('')
wavelength = 2*math.sin(degrees*math.pi/180) * distance
#wavelength formula
print("Wavelength is", f'{wavelength:.4f}', "nm")

print("This program calculates how much Radon-222 is left given time and initial amount")
days = float(input("Please enter the time (days):"))
print('')
initial = float(input("Please enter the initial amount (g):"))
print('')
decay = initial * (math.pow(2, ( -days / 3.8)))
#decay formula
print("Radon-222 left is", f'{decay:.2f}', "g")

print("This program calculates the pressure given moles, volume, and temperature")
moles = float(input("Please enter the number of moles:"))
print('')
volume = float(input("Please enter the volume (m^3):"))
print('')
temperature = float(input("Please enter the temperature (K):"))
print('')
igl = ((moles*8.314*temperature)/volume)/1000
#pressure formula
print("Pressure is", f'{igl:.0f}', "kPa")