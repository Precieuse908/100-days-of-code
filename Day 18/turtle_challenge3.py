import turtle
import random

def draw_shape(num_sides):
    for i in range(num_sides):
        jim.forward(100)
        jim.right(int(360/num_sides))

jim = turtle.Turtle()
colors = [
    'blue', 'red', 'green', 'purple', 'black', 'yellow', 'orange', 'gray', 
    'coral4', 'coral1', 'chocolate', 'DarkOrange4', 'DarkOliveGreen', 
    'cyan', 'cyan4', 'DeepSkyBlue', 'DarkViolet', 'DarkSeaGreen', 'DeepPink4'
]

for sides in range(3,11):
    jim.color(random.choice(colors))
    draw_shape(sides)

turtle.done()