import turtle
import pandas

class State(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color('black')
        self.hideturtle()

    def state_placement(self, name, coord_x, coord_y):
        self.goto(coord_x, coord_y)
        self.write(f"{name}", align="center", font=("Arial", 8, "bold"))

class Scoreboard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color('black')
        self.hideturtle()
    
    def game_finished(self, score_num):
        self.goto(0,0)
        self.write(f"You got {score_num} out of 50 states correct", align="center", font=("Arial", 12, "bold"))
        
screen = turtle.Screen()
screen.title("US States Game")
image = "Day 25/states_naming_game/blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
score_board = Scoreboard()


state_data = pandas.read_csv("Day 25/states_naming_game/50_states.csv")

states_names = state_data.state.to_list()
states_coordinates = [state_data.x.to_list(), state_data.y.to_list()]
state = State()


states_guessed = []
score = 0
while len(states_guessed) < 50: 
    user_answer = screen.textinput(title="Guess the state", prompt="What's another state's name").title()

    if user_answer == 'Exit':
        score_board.game_finished(score)
        break
    else:
        
        if user_answer in states_names:
            if user_answer in states_guessed:
                continue
            index_state = states_names.index(user_answer)
            x_coord = states_coordinates[0][index_state]
            y_coord = states_coordinates[1][index_state]
            state.state_placement(user_answer, x_coord, y_coord)
            score += 1
    
    states_guessed.append(user_answer)

else:
    score_board.game_finished(score)

state_to_learn = [state for state in states_names if state not in states_guessed]
# for state in states_names:
#     if state not in states_guessed:
#         state_to_learn.append(state)


print(f"States to learn are: {state_to_learn}")
turtle.mainloop()