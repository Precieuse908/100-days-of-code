from turtle import Turtle, Screen
import time
import random

class Paddle(Turtle):
    def __init__(self, coord_x, coord_y):
        super().__init__()
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.shape("square")
        self.shapesize(5, 1)
        #self.speed("fastest")
        self.color("white")
        self.penup()
        self.goto(coord_x, coord_y)


    def move_up(self):
        new_y = self.ycor() + 100
        new_x = self.xcor()
        self.goto(new_x, new_y)
        

    def move_down(self):
        new_y = self.ycor() - 100
        new_x = self.xcor()
        self.goto(new_x, new_y)
        

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.move_x = 10
        self.move_y = 10
        self.move_speed = 0.1


    def move(self):
        new_x = self.xcor() + self.move_x
        new_y = self.ycor() + self.move_y
        self.goto(new_x, new_y)

    def bounce(self, axis_pos):
        if axis_pos == "y":
            self.move_y *= -1
        if axis_pos == "x":
            self.move_x *= -1
            self.move_speed *= 0.95

    def missing_paddle(self):
        self.goto(0,0)
        self.move_x *= -1
        self.move()
        self.move_speed = 0.1
        


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.goto(-100, 195)
        self.update_scoreboard()

    
    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 195)
        self.write(self.l_score, align="center", font=("arial", 80, "normal"))
        self.goto(100, 195)
        self.write(self.r_score, align="center", font=("arial", 80, "normal"))

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Arcade Game")
screen.tracer(0)

r_paddle = Paddle(350, 0)
l_paddle = Paddle(-350, 0)
ball = Ball()
scoreboard = ScoreBoard()



screen.listen()
screen.onkey(key="o", fun=r_paddle.move_up)
screen.onkey(key="l", fun=r_paddle.move_down)
screen.onkey(key="q", fun=l_paddle.move_up)
screen.onkey(key="a", fun=l_paddle.move_down)

game_on = True
while game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    

    # collision with top and botton walls
    if ball.ycor() >= 290 or ball.ycor() <= -290:
        ball.bounce("y")

    #collision with paddles
    if (ball.distance(r_paddle) < 50 and ball.xcor() > 320) or (ball.distance(l_paddle) < 50 and ball.xcor() < -320):
        ball.bounce("x")
        

    elif ball.xcor() > 390: #Detection when Right Paddle misses
        scoreboard.l_score += 1
        scoreboard.update_scoreboard()
        ball.missing_paddle()
        
    elif ball.xcor() < -390: #Detection when Left Paddle misses
        scoreboard.r_score += 1
        scoreboard.update_scoreboard()
        ball.missing_paddle()
        

    

screen.exitonclick()