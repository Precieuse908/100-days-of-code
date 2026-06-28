from turtle import Turtle, Screen
import time
import random

class Snake:
    def __init__(self):
        self.snake_body = []
    
    def first_segments(self):
        x_position = 0
        for _ in range(3):
            snake_seg = Turtle(shape="square")
            snake_seg.color("green")
            snake_seg.penup()
            snake_seg.goto(x_position, 0)
            self.snake_body.append(snake_seg)
            x_position -=20

    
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

    def growing_snake(self):
        new_seg = Turtle(shape="square")
        new_seg.color("green")
        new_seg.penup()
        new_position = self.snake_body[-1].pos()
        new_seg.goto(new_position)
        self.snake_body.append(new_seg)


        
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.color("orange")
        self.speed("fastest")
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)
    
    def refresh(self):
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)

    
class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.hideturtle()
        self.goto(0, 280)
        self.color('white')
        self.write(f"Score: {self.score}", align="center", font=("Arial", 12, "bold"))
        
        
    def update_board(self):
        self.clear()
        self.write(f"Score: {self.score}", align="center", font=("Arial", 12, "bold"))
    
    def game_over(self, points):
        self.goto(0, 0)
        self.color('white')
        self.write(f"Game over.\nYour Score: {points}", align="center", font=("Comic Sans MS", 18, "bold"))


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)


food = Food()
score_board = ScoreBoard()
snake = Snake()
snake.first_segments()
game_on = True

screen.listen()
screen.onkey(key="Right", fun=snake.go_right)
screen.onkey(key="Left", fun=snake.go_left)
screen.onkey(key="Up", fun=snake.go_up)
screen.onkey(key="Down", fun=snake.go_down)

while game_on:
    screen.update()
    time.sleep(0.2)
    snake.body_movements()

    #Detect collision with food
    if snake.snake_body[0].distance(food) < 20:
        score_board.score +=1
        score_board.update_board()
        food.refresh()
        snake.growing_snake()

    #Detect collision with wall
    if snake.snake_body[0].pos()[0] >= 300 or snake.snake_body[0].pos()[0] <= -300 or snake.snake_body[0].pos()[1] >= 300 or snake.snake_body[0].pos()[1] <= -300:
        score_board.game_over(score_board.score)
        game_on = False

    #Detect collision with tail
    for snake_segment in snake.snake_body[1:]:
        if snake_segment.distance(snake.snake_body[0]) <= 10:
            score_board.game_over(score_board.score)
            game_on = False

screen.exitonclick()