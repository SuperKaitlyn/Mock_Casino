# Kaitlyn Black
#12/09/25
# Creating a Mock Casino
import Person_Fr as p
import games as g


def validate_player():
    username = input("What's your name, dawg?:  ")

    player_age = int(input("How old are you?:  "))
    if player_age < 21:
        print("Get up outta here fool!!")
        quit()

    player_cash = int(input("Ayo, how much cash do you have? $10 Minimum  "))

    while player_cash < 10:
        print("dang...you're gonna need more than that twin. This is an established business ($10 Minimum)")
        player_cash = int(input("Ayo, how much cash do you have?  "))

    player = p.Person(username, player_cash, player_age)
    return player


def print_menu():
    user_choice = int(input("What game would you like to play?:\n1. Slots\n2. Roulette\n3. Blackjack\n "))
    return user_choice


print("Welcome to the White LoTus! Home of the hottest games eva! \n")

user = validate_player()

print(user)


game_choice = print_menu()

while game_choice != -1:

    if game_choice == 1:
        print("Slots!")
        g.slots(user)
        game_choice = print_menu()

    elif game_choice == 2:
        print("Roulette!")
        g.roulette(user)
        game_choice = print_menu()

    elif game_choice == 3:
        print("Blackjack!")
        g.blackjack(user)
        game_choice = print_menu()
    elif game_choice == -1:
        print("Game Over!")
        quit()

    else:
        print("Sorry, that game is unavailable. Please try again.")
        game_choice = print_menu()


print(user)
print("Thanks for visiting the White LoTus!")

#g.slots(user)
#g.roulette()
#g.blackjack(user)


#2. Give our player some cash to start and let them pick a game
#3. Allow the user to choose another game, or cash out
#4. Whatever the heck else I have to do


