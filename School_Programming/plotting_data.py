# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Madden Schoener
# Section: 527
# Assignment: 12.15 LAB: plotting_data
# Date: 11 25 2023

import numpy
import matplotlib.pyplot as matplotlib

#ohh wow, such cool and helpful comments

#output_file = open(f'{file_name[:-3]}txt', 'w')

#ohh wow, such cool and helpful comments

with open(f'WeatherDataCLL.csv', 'r') as myfile:
    number = myfile.readlines()

number.pop(0)

#print(number)

max = 0

num_list = '0123456789'

period_of_time = 100

day_number = 0
loop = 0

dates = []
temp_maxs = []

avg_wind = []


wind_sum = 0

non_empties = 0
#this starts a bunch of values off for the for loop

#print(number[0])
#1/1/2013,12.3,0.4,84,,56,43

precipitation_numbers = []

humidity_numbers = []


for i in number:
    day_number += 1
    if day_number % period_of_time == 0:
        dates.append(day_number - period_of_time)
        temp_maxs.append(max)
        avg_wind.append(wind_sum / non_empties if non_empties != 0 else 0)
        max = 0
        wind_sum = 0
        non_empties = 0
        #this resets the loop after the period of time duration, the period of time being 100 days

    #print(i)
    peicewise = i.strip().split(',')
    #print(peicewise[-2], peicewise[-1])

    if peicewise[-2] != '':
        if float(peicewise[-2]) > max:
            max = float(peicewise[-2])
            #this takes max temps


    if peicewise[1] != '':
        non_empties += 1
        #print(peicewise[1])
        variable = float(peicewise[1])
        wind_sum += variable
        #this takes the avg wind speed

    if peicewise[2] != '' and peicewise[3] != '':
        precipitation_numbers.append(float(peicewise[2]))

        humidity_numbers.append(float(peicewise[3]))
        #this takes the precipitation data
        


matplotlib.bar(dates, temp_maxs, color = 'blue', width = 20)
matplotlib.bar(dates, avg_wind, color = 'red', width = 20)
matplotlib.title('Maximum Temperature and Average Wind Speed')
#Life be like oooo ahhh
matplotlib.xlabel('Date')
matplotlib.ylabel('Maximum Tempearture (F), Average Wind Speed (MPH)')
matplotlib.show()
#This plots the first line graph, maximimum temp v avg wend speed

matplotlib.hist(avg_wind, color = 'green')
matplotlib.title('Histogram of Average Wind Speed')
matplotlib.xlabel('Average Wind Speed, mph')
matplotlib.ylabel('Number of days (In 100s)')
matplotlib.show()
#this plots the histogram, not 100% sure how it works but it uses the same data as before ran throught the histogram function

matplotlib.scatter(humidity_numbers, precipitation_numbers)
matplotlib.title('Precipitation vs Average Relative Humidity')
matplotlib.xlabel('Humidity Numbers')
matplotlib.ylabel('Number of days (In 100s)')
matplotlib.show()
#This is the scatterplot, I wasn't sure wether or not to average it over the course of gaps, or every instance, as such I did every instance

max = 0

min = 100

num_list = '0123456789'

month = 0
months = []
maxs = []
mins = []
avg_temps = []
total_temps = 0

days = 0

var = '1/'

for i in number:
    #print(i)
    if var != peicewise[0][:2]:

        month += 1
        
        months.append(month)
        maxs.append(max)
        mins.append(min)
        if days != 0:
            avg_temps.append(total_temps / days)
        else:
            avg_temps.append(0)
        days = 0
        total_temps = 0
        #after every month it resets the data, so as to collect for the upcoming month

    

    var = peicewise[0][:2]
    peicewise = i.strip().split(',')
    #print(peicewise[-2], peicewise[-1])

    if peicewise[-2] != '':
        if int(peicewise[-2]) > max:
            max = int(peicewise[-2])
            max_date = peicewise[0]
            #takes the max temp

    if peicewise[-1] != '':   
        if int(peicewise[-1]) < min:
            min = int(peicewise[-1])
            min_date = peicewise[0]
            #takes the min temp

    if peicewise[4] != '':
        days += 1
        total_temps += float(peicewise[4])
        #takes the avg temps

matplotlib.bar(months, avg_temps, color = 'yellow', width = 20)
matplotlib.title('Temperature by Month')
matplotlib.plot(months, maxs, color = 'red')
matplotlib.plot(months, mins, color = 'blue')
matplotlib.xlabel('Months')
matplotlib.ylabel('Maximum Tempearture (F)')
matplotlib.show()
#Ok, so I think I'm supposed to average the temps by months, but I am not 100% sure and this seems like the proper solution, as such this is the solution I chose
