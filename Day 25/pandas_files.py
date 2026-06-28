import pandas

data = pandas.read_csv("Day 25/weather_data.csv")

temp_list = data["temp"].to_list()
# data_dict = data.to_dict()

# print(data_dict)
# print(type(temp_list[0]))

'''
#sum_temp = 0
average =   sum(temp_list) / len(temp_list)
print(f"{average:.2f}")

#or

print(f"{data["temp"].mean():.3f}")
print(data["temp"].max())
# for temp in temp_list:
#     sum_temp += temp
'''

'''
#get data in column
print(data.temp) #pandas library conevry columns titles to attributes 
'''
'''
#get data in row
print(data[data.day == "Monday"])
'''

'''
#maximun temperature
max_temp = max(temp_list)
print(data[data.temp == max_temp])

# or

print(data[data.temp == data.temp.max()])

'''

monday = data[data.day == "Monday"]

monday_temp_fahrenheit = (monday.temp[0] * (9/5)) + 32 #there is a difference between monday.temp[0] & maonday.temp
print("Monday temperature in fahrenheit: ", monday_temp_fahrenheit)