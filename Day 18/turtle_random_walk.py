import turtle
import random

# def next_direction(mvt):
#     if mvt == 'fd':
#         jim.forward(25)
#     elif mvt == 'bk':
#         jim.backward(25)
#     elif mvt == 'rt':
#         jim.right(90)
#     elif mvt == 'lt':
#         jim.left(90)
    
def random_color():
    r= random.randint(0,255)
    g= random.randint(0,255)
    b= random.randint(0,255)

    return (r, g, b)

directions = [0, 90, 180, 270]
#movements = ['fd', 'bk', 'rt', 'lt']

jim = turtle.Turtle()
turtle.colormode(255)
jim.pensize(10)
jim.speed(10)

for _ in range(200):
    jim.pencolor(random_color())
    jim.forward(25)
    jim.setheading(random.choice(directions))



turtle.done()