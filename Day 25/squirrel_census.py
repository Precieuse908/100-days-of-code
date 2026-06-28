import pandas

squirrel_data = pandas.read_csv("Day 25/Squirrel_Data.csv")

squirrel_colors = squirrel_data["Primary Fur Color"]


'''
color_count = {}
for color in squirrel_colors:
    if pandas.notna(color):
        if color not in color_count.keys():
            color_count[color] = 0
        color_count[color] += 1

data_colors_dict = {
    "Fur Color": list(color_count.keys()),
    "Count": list(color_count.values())
}

squirrel_count = pandas.DataFrame(data = data_colors_dict)

squirrel_count.to_csv("Day 25/squirrel_counts01.csv")
'''


# or


'''
# This does the loop, the NaN skipping, and the counting all in one line
color_counts = squirrel_colors.value_counts()
color_counts.to_csv("Day 25/squirrel_counts02.csv")
'''


#or 

gray_squirrels_count = len(squirrel_data[squirrel_colors == 'Gray'])
cinnamon_squirrels_count = len(squirrel_data[squirrel_colors == 'Cinnamon'])
black_squirrels_count = len(squirrel_data[squirrel_colors == 'Black'])

colors_dict = {"Fur color": ["Gray", "Cinnamon", "Black"],
               "count": [gray_squirrels_count, cinnamon_squirrels_count, black_squirrels_count]}

colors_count = pandas.DataFrame(data= colors_dict)
colors_count.to_csv("Day 25/squirrel_counts03.csv")
