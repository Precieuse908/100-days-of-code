from turtle import Turtle, Screen

jim = Turtle()
screen = Screen()

def go_right():
    jim.setheading(0)
    jim.forward(50)

def go_left():
    jim.setheading(180)
    jim.forward(50)

def go_up():
    jim.setheading(90)
    jim.forward(50)

def go_down():
    jim.setheading(270)
    jim.forward(50)

def clockwise():
    jim.circle(100)

def counter_clockwise():
    jim.circle(-100)

def clear_map():
    jim.clear()
    jim.teleport(0, 0)
    jim.setheading(0)




screen.listen()
screen.onkey(key="Right", fun=go_right)
screen.onkey(key="Left", fun=go_left)
screen.onkey(key="Up", fun=go_up)
screen.onkey(key="Down", fun=go_down)
screen.onkey(key="d", fun=clockwise)
screen.onkey(key="a", fun=counter_clockwise)
screen.onkey(key="c", fun=clear_map)
screen.exitonclick()