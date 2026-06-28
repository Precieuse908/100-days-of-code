print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))


'''if tip == 10:
    total = (bill * 1.10) / people
elif tip == 12:
    total = (bill * 1.12)/ people
elif tip == 15:
    total = (bill * 1.15)/ people
else:
    total = (bill * (1 + tip/100)) / people'''

total = (bill * (1 + tip/100)) / people

print(f"Each person should pay ${round(total,2)}")