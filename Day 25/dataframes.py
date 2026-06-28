import pandas


data_dict = {"students": ["Amy", "James", "Angela"],
             "Scores": [76, 56, 68] }

data_pandas = pandas.DataFrame(data = data_dict)

data_pandas.to_csv("Day 25/new_data.csv")

#print(data_pandas)