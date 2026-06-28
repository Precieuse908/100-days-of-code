from turtle import Turtle, Screen
import time
import random

class Snake:
    def __init__(self):
        self.snake_body = []
    
    def first_segments(self):
        x_position = 0
        for _ in range(3):
            snake_seg = Turtle(shape="circle")
            snake_seg.color("brown")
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
        new_seg = Turtle(shape="circle")
        new_seg.color("brown")
        new_seg.penup()
        new_position = self.snake_body[-1].pos()
        new_seg.goto(new_position)
        self.snake_body.append(new_seg)

    def reset(self):
        for seg in self.snake_body:
            seg.goto(1000, 1000)
        self.snake_body.clear()
        self.first_segments()

class Obstacle:
    def __init__(self):
        self.positions = [(-290,110), (-270,110), (-250,110), (-230,110), (-210,110), (-190,110), (-170,110), (-150,110), (-130,110), (-110,110), (-110,-290), (-110,-270), (-110,-250), (-110,-230), (-110,-210), (290,-110), (270,-110), (250,-110), (230,-110), (210,-110),(190,-110),(170,-110), (60,110), (110,290), (110,270)]
        self.obstacles = []
        
    def build_obstacles(self):
        for position in self.positions:
            new_obs = Turtle(shape="square")
            new_obs.color("green")
            new_obs.penup()
            new_obs.goto(position)
            self.obstacles.append(new_obs)

        
class Food(Turtle): 
    def __init__(self, obstacle_list):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.color("orange")
        self.speed("fastest")
        self.refresh(obstacle_list)

    def refresh(self, obstacle_list):
        while True:
            random_x = random.randint(-12, 12) * 20
            random_y = random.randint(-12, 12) * 20
            
            # Check if the new spot is too close to ANY obstacle
            too_close = False
            for obs in obstacle_list:
                if obs.distance(random_x, random_y) < 50: # If too close to even one
                    too_close = True
                    break
            
            # If we checked all obstacles and none were too close, we found a good spot
            if not too_close:
                self.goto(random_x, random_y)
                break


    
class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.goto(0, 280)
        self.color('white')
        self.score = 0
        with open("Day 21/data.txt") as file:
            self.high_score = int(file.read())
        self.write(f"Score: {self.score}   High Score: {self.high_score}", align="center", font=("Arial", 12, "bold"))
        
        
    def update_board(self):
        self.clear()
        self.write(f"Score: {self.score}   High Score: {self.high_score}", align="center", font=("Arial", 12, "bold"))

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("Day 21/data.txt", mode="w") as file:
                file.write(str(self.high_score))
        self.score = 0
        self.update_board()

    
    # def game_over(self, points):
    #     self.goto(0, 0)
    #     self.color('white')
    #     self.write(f"Game over.\nYour Score: {points}", align="center", font=("Comic Sans MS", 18, "bold"))


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)


score_board = ScoreBoard()
snake = Snake()
obstacle = Obstacle()
food = Food(obstacle.obstacles)

snake.first_segments()
obstacle.build_obstacles()



game_on = True

screen.listen()
screen.onkey(key="Right", fun=snake.go_right)
screen.onkey(key="Left", fun=snake.go_left)
screen.onkey(key="Up", fun=snake.go_up)
screen.onkey(key="Down", fun=snake.go_down)

while game_on:
    screen.update()
    time.sleep(0.15)
    snake.body_movements()



    #Detect collision with food
    if snake.snake_body[0].distance(food) < 20:
        score_board.score +=1
        score_board.update_board()
        food.refresh(obstacle.obstacles)
        snake.growing_snake()
    
    #detect collision with obstacles
    for obs_turtle in obstacle.obstacles:
        if snake.snake_body[0].distance(obs_turtle) <= 15:
            # score_board.game_over(score_board.score)
            # game_on = False
            score_board.reset()
            snake.reset()
            food.refresh(obstacle.obstacles)

    #Detect collision with wall
    if snake.snake_body[0].pos()[0] >= 300 or snake.snake_body[0].pos()[0] <= -300 or snake.snake_body[0].pos()[1] >= 300 or snake.snake_body[0].pos()[1] <= -300:
        # score_board.game_over(score_board.score)
        # game_on = False
        score_board.reset()
        snake.reset()
        food.refresh(obstacle.obstacles)

    #Detect collision with tail
    for snake_segment in snake.snake_body[1:]:
        if snake_segment.distance(snake.snake_body[0]) <= 10:
            # score_board.game_over(score_board.score)
            # game_on = False
            score_board.reset()
            snake.reset()
            food.refresh(obstacle.obstacles)

screen.exitonclick()