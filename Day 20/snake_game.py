from turtle import Turtle, Screen
import time

class Movements:
    def __init__(self, list_segments):
        self.snake_body = list_segments
        
    
    def body_movements(self):
        for segment_index in range (len(self.snake_body)-1, 0, -1):
            next_position = self.snake_body[segment_index-1].pos()
            self.snake_body[segment_index].goto(next_position)
        self.snake_body[0].forward(20)

    def go_right(self):
        if self.snake_body[0].heading() != 0 and self.snake_body[0].heading() != 180:
            self.snake_body[0].setheading(0)
        

    def go_left(self):
        if self.snake_body[0].heading() != 180 and self.snake_body[0].heading() != 0:
            self.snake_body[0].setheading(180)
        

    def go_up(self):
        if self.snake_body[0].heading() != 90 and self.snake_body[0].heading() != 270:
            self.snake_body[0].setheading(90)


    def go_down(self):
        if self.snake_body[0].heading() != 270 and self.snake_body[0].heading() != 90:
            self.snake_body[0].setheading(270)
        


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

x_position = 0
segments = []
for snake in range(3):
    snake_seg = Turtle(shape="square")
    snake_seg.color("green")
    snake_seg.penup()
    snake_seg.goto(x_position, 0)
    segments.append(snake_seg)
    x_position -=20

game_on = True
snake_movements = Movements(segments)

screen.listen()
screen.onkey(key="Right", fun=snake_movements.go_right)
screen.onkey(key="Left", fun=snake_movements.go_left)
screen.onkey(key="Up", fun=snake_movements.go_up)
screen.onkey(key="Down", fun=snake_movements.go_down)

while game_on:
    screen.update()
    time.sleep(0.4)
    snake_movements.body_movements()
    




screen.exitonclick()