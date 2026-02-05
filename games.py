# Kaitlyn Black
#12/09/25
# Hold the person class

# Slots
# Roulette
# Blackjack

import random as r
import Person_Fr as p
import time

def slots(player):
    items = ['7', '3', '2', '1', 'Cherry']
    combos = {
        '777':100,
        '333': 75,
        '222': 50,
        '111': 25,
        'CherryCherryCherry': 10,
        '773': 5,
        '332' : 5,
        '232' : 5,
    }
    print("Welcome to slots!")
    user_start = int(input("Enter 1 to enter a coin or (-1 to exit): \n"))

    while user_start != 1:
        player.set_wallet(-1)
    print("Spinning...")
    slot1 = r.choice(items)
    time.sleep(1)
    print(f"First one is a {slot1}...")
    slot2 = r.choice(items)
    time.sleep(1)
    print(f"Second one is a {slot2}...")
    slot3 = r.choice(items)
    time.sleep(1)
    print(f"Oh shoot you got a {slot3}...")

    slot_result = slot1 + slot2 + slot3
    if slot_result in combos:
        print(f"You won big! Result: {slot_result} Winnings: ${combos[slot_result]}")
        player.set_wallet(combos[slot_result])
    else:
        print(f"Sorry, you lost buddy old pal heh >:) Your slot result was {slot_result}\n")


    user_start = int(input("Press 1 to give it another go ;) or -1 if you're ready to go :("))


def roulette(player):

    colors = ["red", "black"]
    numbers = [1,2,3,4,5,6,7,8,9,10,0]

    validate = False

    user_start = int(input("Enter 1 to enter a coin to place your bet:    \n-1 to stop:"))

    while validate is False:
        if user_start > player.get_wallet():
            print("You're gonna need some more than that buddy! Enter an amount that is less than or equal to your wallet")
            user_start = int(input("Enter your bet to play (-1 to stop: "))
        else:
            print("Perfect amount!")
            validate = True


    while user_start != -1:
        player.set_wallet(-user_start)
        user_number = int(input("Enter your number (0-10):  "))
        user_color = input("Enter your color. Either red or black:  ")



        spin = r.choice(colors) + ":" + str(r.choice(numbers))

        print(spin)

        if "0" in spin and user_number == 0:
            print("JACKPOT BABY!")
            player.set_wallet(user_start ** 2)
        if "red" in spin and user_color.lower() == "red":
            print("Red is in!")
            if str(user_number) in spin:
                print("You win big! You picked the right color and number!")
                player.set_wallet((user_start * 2) + user_start)

            else:
                print("You picked red! Nice 50/50 shot")
                player.set_wallet(user_start)



        elif "black" in spin and user_color.lower() == "black":
            print("Black is in!")
            if str(user_number) in spin:
                print("You win big! You picked the right color and number!")
            print("You picked black! Nice 50/50 shot")

        else:
            print("You picked totally wrong :(")
            print(f"The wheel landed on... {spin}")
        user_start = int(input("Enter your bet to play (-1 to stop: "))
    print("Thank you for playing!")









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