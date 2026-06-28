import turtle

color = ['black', '']
jim = turtle.Turtle()
jim.shape('arrow')

for _ in range(15):
    jim.forward(10)
    jim.penup()
    jim.forward(10)
    jim.pendown()

# for step in range(10):
#     jim.color(color[step%2])
#     jim.forward(10)

# jim.color('black')
turtle.done()