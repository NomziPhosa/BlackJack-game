from art import logo
import random

def get_random_card(card_list):
    return random.choice(card_list)

def sum_score(a_list):
    total = 0
    for item in a_list:
        total += item
    for value in a_list:
        if total > 21:
            if value == 11:
                total -= 11
                total += 1
    return total

def end_of_game(user_list, dealer_list, user_mark, dealer_mark):
    print(f"Your final hand: {user_list}, final score: {user_mark}")
    print(f"Computer's final hand: {dealer_list}, final score: {dealer_mark}")


cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def blackjack():
    print(logo)

    user_cards, dealer_cards = [], []

    dealer_cards.append(get_random_card(cards))  # get first card
    user_cards.append(get_random_card(cards))  # get first card for the user
    user_cards.append(get_random_card(cards))  # get second card for the user

    # calculate and print scores
    user_score = sum_score(user_cards)
    dealer_score = dealer_cards[0]

    print(f"Your cards {user_cards}, current score: {user_score}")
    print(f"Computer's first card: {dealer_cards[0]}")
    if user_score == 21:
        end_of_game(user_cards, dealer_cards, user_score, dealer_score)
        print(f"You win!")
        return

    while True:
        another_card = input("Type 'y' to get another card, 'n' to pass: ").lower()

        if another_card == "y":
            user_cards.append(get_random_card(cards))
            user_score = sum_score(user_cards)

            if user_score > 21:
                print(f"Your cards {user_cards}, current score: {user_score}")
                print(f"Computer's first card: {dealer_cards[0]}")
                end_of_game(user_cards, dealer_cards, user_score, dealer_score)
                print(f"You went over. You lose!")
                return
            else:
                print(f"Your cards {user_cards}, current score: {user_score}")
                print(f"Computer's first card: {dealer_cards[0]}")

        else:
            while dealer_score < 17:
                dealer_cards.append(get_random_card(cards))
                dealer_score = sum_score(dealer_cards)

            if dealer_score > 21:
                end_of_game(user_cards, dealer_cards, user_score, dealer_score)
                print(f"Opponent went over. You win!")
                return

            elif dealer_score == user_score:
                end_of_game(user_cards, dealer_cards, user_score, dealer_score)
                print(f"It's a draw!")
                return

            elif dealer_score > user_score:
                end_of_game(user_cards, dealer_cards, user_score, dealer_score)
                print(f"Opponent wins!")
                return

            else:
                end_of_game(user_cards, dealer_cards, user_score, dealer_score)
                print(f"You win.")
                return

#asking the user
answer = input("Do you want to play a game of BlackJack? Type 'y' or 'n': ").lower()
while answer == "y":
    blackjack()
    answer = input("Do you want to play a game of BlackJack? Type 'y' or 'n': ").lower()
