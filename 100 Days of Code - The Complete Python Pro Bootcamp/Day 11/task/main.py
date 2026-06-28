from art import logo
import random as rnd

print(logo)

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
while game != 'y' and game != 'n':
    print('Enter a valid choice.')
    game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()

while game == 'y':
    cards_user = []
    cards_computer = []
    for i in range(2):
        cards_user.append(rnd.choice(cards))
        cards_computer.append(rnd.choice(cards))


    print(f"Your cards: {cards_user}, current score: {sum(cards_user)}")
    print(f"computer's first card: {cards_computer[0]}")


    if sum(cards_computer) == 21:
        print('The computer win with a Blackjack!')
    elif sum(cards_user) == 21:
        print('You win with a Blackjack!')
    else:
        flag = True
        while flag:
            if sum(cards_user) > 21:
                if 11 in cards_user:
                    cards_user[cards_user.index(11)] = 1
                    if sum(cards_user) > 21:
                        print(f"Your final hand: {cards_user}, final score: {sum(cards_user)}")
                        print(f"Computer's final hand: {cards_computer}, final score: {sum(cards_computer)}")
                        print('hahaYou went over. You lose!')
                        break
                else:
                    print(f"Your final hand: {cards_user}, final score: {sum(cards_user)}")
                    print(f"Computer's final hand: {cards_computer}, final score: {sum(cards_computer)}")
                    print('You went over. You lose!')
                    break
            else:
                while True:
                    choice = input("Type 'y' to get another card, type 'n' to pass: ")
                    while choice != 'y' and choice != 'n':
                        print('Enter a valid choice.')
                        choice = input("Type 'y' to get another card, type 'n' to pass: ")

                    if choice == 'y':
                        cards_user.append(rnd.choice(cards))
                        print(f"Your cards: {cards_user}, current score: {sum(cards_user)}")
                        print(f"computer's first card: {cards_computer[0]}")
                        break

                    else:
                        while sum(cards_computer) <= 16:
                            cards_computer.append(rnd.choice(cards))

                        print(f"Your final hand: {cards_user}, final score: {sum(cards_user)}")
                        print(f"Computer's final hand: {cards_computer}, final score: {sum(cards_computer)}")
                        if sum(cards_user) > sum(cards_computer):
                            print('You win!')
                            flag = False
                            break
                        elif sum(cards_computer) > sum(cards_user):
                            print('Computer wins!')
                            flag = False
                            break
                        else:
                            print('Its a draw!')
                            flag = False
                            break

    game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
    while game != 'y' and game != 'n':
        print('Enter a valid choice.')
        game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()

    print('\n' * 20)






