"""from turtle import Turtle, Screen

timmy = Turtle()
timmy.shape("turtle")
timmy.color("green")
timmy.forward(100)

my_screen = Screen()
my_screen.exitonclick()

"""

from prettytable import PrettyTable

table = PrettyTable()

table.add_column("Pokemon Name", ["Pikachu", "Squirtle", "Charmander"])
table.add_column("Type", ["Electric", "Fire", "Water"])
print(table.align)
table.align = 'l'

print(table)
