MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": [300, 'ml'],
    "milk": [200, 'ml'],
    "coffee": [100, 'g']
}
money = 0
coins = {"quarters": 0.25, "dimes": 0.10, "nickels": 0.05, "pennies": 0.01}

def check_resources(coffee):
    for product in MENU[coffee]["ingredients"]:
        if MENU[coffee]["ingredients"][product] > resources[product][0]:
            return False, product
    return True, None

def process_coins():
    total = 0
    print("Please insert coins")
    for coin in coins.keys():
        while True:
            try:
                cash = int(input(f"How many {coin}?: "))
                total += cash * coins[coin]
                break
            except ValueError:
                print("Invalid option. Please insert a number")
    return total

def making_coffee():
    checking_res = check_resources(coffee=choice)
    if not checking_res[0]:
        print(f"sorry, there is not enough {checking_res[1]}")
    else:
        money_inserted = process_coins()
        if money_inserted < MENU[choice]["cost"]:
            print("Sorry, you don't have enough money")
        else:
            if money_inserted > MENU[choice]["cost"]:
                change = money_inserted - MENU[choice]["cost"]
                print(f"Here is your change: {change}")

            for resource in resources.keys():
                resources[resource][0] -= MENU[choice]["ingredients"][resource]

            print(f"Here is your {choice}☕. Enjoy!")

    return resources


while True:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

    if choice in MENU.keys():
        resources = making_coffee()
        money += MENU[choice]["cost"]

    elif choice == 'report':
        for key, value in resources.items():
            print(f"{key}: {value[0]} {value[1]}")
        print(f"money: ${money}")

    elif choice == 'off':
        break

    else:
        print("Please insert a valid option. You can either: \n1. Ask for report. Type 'report' \n2. Turn the machine off. Type 'off' \n3. Order a 'cappuccino', 'espresso' or 'latte'.")





