import Person_Fr as p

import random as r



def validate_player():
    print("Welcome to The White LoTus! We're from that one Avatar cartoon")

def print_menu():
    user_choice = int(input("What game would you like to play?:\n1. Slots\n2. Roulette\n3. Blackjack\n "))

    return user_choice

def blackjack(player):
    cards = [2,3,4,5,6,7,8,9,10,'J','Q','K','A']


    def hit():
        card = r.choice(cards)

        if card == "A":
            #randomly assign a value to A, 1 or 11
            value = r.choice([1,11])

        elif type(card) == str:
            value = 10
        else:
            value = card


        return value

    def check_value(cards_in_play):
        if sum(cards_in_play) > 21:
            return -1
        if sum(cards_in_play) == 21:
            return 1
        return 0


    busted = False

    dealer_cards = [hit(), hit()]
    player_cards = [hit(), hit()]

    print(f"Player cards: {player_cards}")
    print(f"Dealer cards: {dealer_cards}")


    while not busted:
        player_hit = int(input("Do you want to hit or stay?\n1. Hit \n2. Stay"))

        if player_hit == 1:
            player_cards.append(hit())

            if check_value(player_cards) == 1:
                print(f"Player cards: {player_cards}")
                print("You win!~")
                busted = True
            elif check_value (player_cards) == -1:
                print(f"Player cards: {player_cards}")
                print("You lost! Na Na")
                busted = True
            else:
                print(f"Player cards: {player_cards}")

        elif player_hit == 2:

            dealer_choice = r.choice([1,2])

            if dealer_choice == 1:
                dealer_cards.append(hit())


                if check_value(dealer_cards) == 1:
                    print(f"Dealer cards: {dealer_cards}")
                    print("You win!~")
                    busted = True
                elif check_value(dealer_cards) == -1:
                    print(f"Dealer cards: {dealer_cards}")
                    print("Dealer lost! You win!")
                    busted = True
                else:
                    print(f"Dealer cards: {dealer_cards}")
            else:
                print("Dealer decides to stay...")
                if check_value(dealer_cards) == 1:
                    print("Dealer wins, you lose!")
                    busted = True
                elif check_value(dealer_cards) == -1:
                    print("Dealer loses, you win!")
                    busted = True
                else:
                    if sum(player_cards) < sum(dealer_cards):
                        print("You win by decision!")
                        busted = True