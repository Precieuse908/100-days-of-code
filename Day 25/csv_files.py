
# with open("Day 25/weather_data.csv") as file:
#     weather_data = file.readlines()

# print(weather_data)

import csv

#temperatures = []
with open("Day 25/weather_data.csv") as file:
    data = csv.reader(file)
    temperatures = []
    for row in data:
        if row[1] != 'temp':
            temperatures.append(int(row[1]))
        


    print(temperatures)
