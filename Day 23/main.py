from turtle import Turtle, Screen
import random
import time


class CarManager():
    def __init__(self):
        self.all_cars = []
        self.colors = ["red", "yellow", "purple", "orange", "blue", "green"]
        self.mov_dist = -5
        self.mov_increment = -10
        
    
    def cars(self):
        coord_x = 300
        random_y = random.randint(-240, 240)
        car = Turtle()
        car.shape("square")
        car.penup()
        car.color(random.choice(self.colors))
        car.shapesize(1, 2)
        car.goto(coord_x, random_y)
        self.all_cars.append(car)

    def moving_car(self):
        for car_element in self.all_cars[:]:
            car_element.forward(self.mov_dist)
            
            if car_element.xcor() <= -320:
                self.all_cars.remove(car_element)

            


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(0, -280)
        self.setheading(90)

    def move_player(self):
        self.forward(10)

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.level = 1
        self.goto(-250, 250)
        self.update_score()

    def update_score(self):
        self.clear()
        self.goto(-250, 250)
        self.write(f"Level {self.level}", align="center", font=("courrier", 20, "normal"))

    def game_over(self):
        self.goto(0,0)
        self.write(f"Game Over", align="center", font=("courrier", 24, "normal"))


screen = Screen()
screen.setup(height=600, width=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
score_board = Scoreboard()

screen.listen()
screen.onkey(key="Up", fun=player.move_player)

game_on = True
loop_time = 0
while game_on:
    time.sleep(0.1)
    screen.update()

    if loop_time >= 6:
        car_manager.cars()
        loop_time = 0
    else:
        loop_time += 1

    car_manager.moving_car()

    #Turtle arrives at the end
    if player.ycor() >= 260:
        score_board.level += 1
        score_board.update_score()
        car_manager.mov_dist += car_manager.mov_increment
        player.goto(0, -280)

    #collision with moving cars
    for every_car in car_manager.all_cars:
        if player.distance(every_car) <= 25:
            score_board.game_over()
            game_on = False










screen.exitonclick()