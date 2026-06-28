import random
from art import logo, logo_2

def validate(num):
    while True:
        try:
            int(num)
            break
        except ValueError:
            print('Please enter a valid number')
            num= input('Try again: ')

    return int(num)

print(logo)
print('Welcome to the Number Guessing Game!')
print('I am thinking of a number between 1 and 100.')
goal = random.randint(1, 100)
level = {'easy':10, 'hard': 5}
choice = input("Choose a difficulty level. Type 'easy' or 'hard': ").lower()
while choice != 'easy' and choice != 'hard':
    print('Please choose a difficulty level.')
    choice = input("Choose a difficulty level. Type 'easy' or 'hard': ").lower()

for i in range(level[choice]):
    print(f"You have {level[choice]-i} attempts remaining")
    guess = validate(input("Guess a number: "))

    if abs(guess - goal) <= 5 and guess != goal:
        print('close. \nGuess again.')
    elif guess > goal:
        print('too high. \nGuess again.')
    elif guess < goal:
        print('too low. \nGuess again.')
    else:
        print('Correct. You win!!')
        print(logo_2)
        break

    if i == level[choice]-1:
        print('You lose!!')
        print(f"The number i was thinking of was {goal}")