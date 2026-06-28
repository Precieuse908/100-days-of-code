import turtle

jimmy_the_turtle = turtle.Turtle()
jimmy_the_turtle.shape('arrow')
jimmy_the_turtle.color('red')

for i in range(4):
    jimmy_the_turtle.forward(100)
    jimmy_the_turtle.right(90)


turtle.done()