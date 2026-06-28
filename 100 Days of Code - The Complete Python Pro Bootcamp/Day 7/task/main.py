import random
from hangman_words import word_list
from hangman_art import *

# TODO-1: - Update the word list to use the 'word_list' from hangman_words.py

lives = 6
print(logo)
# TODO-3: - Import the logo from hangman_art.py and print it at the start of the game.

chosen_word = random.choice(word_list)
#print(chosen_word)

placeholder = []
for letter in chosen_word:
    placeholder.append('_')
print("".join(placeholder))

word_guessed = []
while lives > 0:

    guess = input("Guess a letter: ").lower()
    if guess not in word_guessed:
        word_guessed.append(guess)
    else:
        print(f"You have already guessed {guess}")
        continue

    for i in range(0, len(chosen_word)):
        if chosen_word[i] == guess:
            placeholder[i] = guess
            # print('lives_1: ', lives)

    # if the guess is wrong take out one live
    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        # print('lives_2: ', lives)

    print("".join(placeholder))

    # check if the player has already guessed all the letters
    if '_' not in placeholder:
        print("****************************YOU WIN****************************")
        break

    print(stages[lives])
    print(f"****************************<???>/{lives} LIVES LEFT****************************")

if lives == 0:
    print(f"***********************YOU LOSE**********************")
    print(f"IT WAS {chosen_word}.")



    # TODO-6: - Update the code below to tell the user how many lives they have left

    # TODO-4: - If the user has entered a letter they've already guessed, print the letter and let them know.


    # TODO-5: - If the letter is not in the chosen_word, print out the letter and let them know it's not in the word.
    #  e.g. You guessed d, that's not in the word. You lose a life.


            # TODO 7: - Update the print statement below to give the user the correct word they were trying to guess.
            #print(f"***********************YOU LOSE**********************")


        #print("****************************YOU WIN****************************")

    # TODO-2: - Update the code below to use the stages List from the file hangman_art.py
