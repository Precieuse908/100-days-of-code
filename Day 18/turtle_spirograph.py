import turtle as t
import random 

    
def random_color():
    r= random.randint(0,255)
    g= random.randint(0,255)
    b= random.randint(0,255)

    return (r, g, b)

jim = t.Turtle()
t.colormode(255)
jim.speed("fastest")
heading = 0
gap_size = 5

for _ in range(int(360/gap_size)):
    jim.color(random_color())
    jim.setheading(heading)
    jim.circle(100)
    heading += gap_size

t.done()