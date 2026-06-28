import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

computer_winning_rule = [[0, 2], [2, 1], [1, 0]]
image_game = [rock, paper, scissors]
computer_choice = random.randint(0,2)

player_choice = int(input("What do you choose? Type 0 for rock, 1 for paper, 2 for scissors: "))

if player_choice >=0 and player_choice <= 2:
    print(image_game[player_choice])
    print(f"computer chose \n {image_game[computer_choice]}")
else:
    print("You typed an invalid option. You lose!")


if computer_choice == player_choice:
    print("It is a draw")
elif [computer_choice, player_choice] in computer_winning_rule:
    print("You lose!")
else:
    print("You win!!!")