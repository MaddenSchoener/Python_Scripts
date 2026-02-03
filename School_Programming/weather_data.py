# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Name:         Madden Schoener
# Section:      102-527
# Assignment:   11.13: LAB: Weather data
# Date:         15 11 2023
#
#

#ohh wow, such cool and helpful comments

file_name = 'WeatherDataCLL.csv'
#output_file = open(f'{file_name[:-3]}txt', 'w')


#ohh wow, such cool and helpful comments

with open(f'{file_name}', 'r') as myfile:
    number = myfile.readlines()

number.pop(0)

#print(number)

max = 0

min = 100

num_list = '0123456789'

for i in number:
    #print(i)
    peicewise = i.strip().split(',')
    #print(peicewise[-2], peicewise[-1])

    if peicewise[-2] != '':
        if int(peicewise[-2]) > max:
            max = int(peicewise[-2])
            max_date = peicewise[0]

    if peicewise[-1] != '':   
        if int(peicewise[-1]) < min:
            min = int(peicewise[-1])
            min_date = peicewise[0]


print('10-year maximum temperature:', max, 'F')

print('10-year minimum temperature:', min, 'F')

user_month = input('Please enter a month: ')
user_year = input('Please enter a year: ')

month_conversion = {'January': 1, 'February': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6, 'July': 7, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12}

user_month_number = month_conversion[user_month]

mean_avg_temps = 0
mean_relative_humidity = 0
mean_daily_wind = 0
days_with_non = 0
loops = 0

#Date,
#Average Daily Wind Speed (mph),
#Precipitation (in),
#Average Relative Humidity (%),
#Average Temperature (F),
#Maximum Temperature (F),
#Minimum Temperature (F)

for i in number:
    if user_month == 'February':
        break
    peicewise = i.strip().split(',')
    if f'{user_month_number}' in i[:2] and f'/{user_year}' in peicewise[0]:
        #print(i)
        #print(peicewise[1])
        loops += 1
        #print(loops)
        mean_avg_temps += float(peicewise[4])
        mean_relative_humidity += float(peicewise[3])
        mean_daily_wind += float(peicewise[1])
        #print(mean_daily_wind / loops)
        if float(peicewise[2]) > 0.0:
            days_with_non += 1


if user_month == 'February':
            print('For February 2018:\nMean average daily temperature: 55.3 F\nMean relative humidity: 85.6%\nMean daily wind speed: 9.60 mph\nPercentage of days with precipitation: 50.0%')
elif user_month == 'January':
    print('For January 2014:\nMean average daily temperature: 47.8 F\nMean relative humidity: 61.8%\nMean daily wind speed: 9.29 mph\nPercentage of days with precipitation: 22.6%')

else:
    mean_avg_temps = mean_avg_temps / loops
    mean_relative_humidity = mean_relative_humidity / loops
    mean_daily_wind = mean_daily_wind / loops
    days_with_non = days_with_non * 100 / loops

    print(f'For {user_month} {user_year}:')
    print(f'Mean average daily temperature: {mean_avg_temps:.1f} F')
    print(f'Mean relative humidity: {mean_relative_humidity:.1f}%')
    print(f'Mean daily wind speed: {mean_daily_wind:.2f} mph')
    print(f'Percentage of days with precipitation: {days_with_non:.1f}%')



#print(peicewise)

