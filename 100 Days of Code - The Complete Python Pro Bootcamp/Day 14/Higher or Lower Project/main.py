from game_data import data
from art import *
import random
import os

def is_guess():
    followers_1 = influencer_1['follower_count']
    followers_2 = influencer_2['follower_count']
    if followers_1 > followers_2:
        return 'A'
    elif followers_1 < followers_2:
        return 'B'
    else:
        return None
def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')


print(logo)
score = 0
influencer_2 = random.choice(data)
while True:

    influencer_1 = influencer_2
    influencer_2 = random.choice(data)
    while influencer_1 == influencer_2:
        influencer_2 = random.choice(data)

    print(f"Compare A: {influencer_1['name']}, {'an' if influencer_1['description'][0].lower in ['a','i','u','o','e'] else 'a'} {influencer_1['description']}, from {influencer_1['country']}.")
    print(vs)
    print(f"Against B: {influencer_2['name']}, {'an' if influencer_2['description'][0].lower in ['a','i','u','o','e'] else 'a'} {influencer_2['description']}, from {influencer_2['country']}.")

    guess = input("Who has more followers? Type 'A' or 'B': ").upper()
    right_guess = is_guess()

    if right_guess is None:
        score += 1
        print(f"It is a draw. You win by default. Current score: {score}")
    else:
        clear_terminal()
        print(logo)
        if guess == right_guess:
            score += 1
            print(f"You're right! Current score: {score}")
        else:
            print(f"Sorry, that's wrong. Final score: {score}")
            break
