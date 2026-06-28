from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_menu = Menu()
make_coffee = CoffeeMaker()
money = MoneyMachine()

while True:
    options = coffee_menu.get_items()
    choice = input(f"What would you like? ({options}): ")
    if choice == "off":
        break
    elif choice == "report":
        make_coffee.report()
        money.report()
    else:
        item = coffee_menu.find_drink(choice)
        if item:
            if make_coffee.is_resource_sufficient(item):
                if money.make_payment(item.cost):
                    make_coffee.make_coffee(item)




    