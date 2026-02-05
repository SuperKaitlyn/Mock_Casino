# Kaitlyn Black
#12/09/25
# Hold the person class


class Person:

    def __init__(self, name, cash, age):
        self.name = name
        self.wallet = cash
        self.age = age


    def __str__(self):
        return f"Name: {self.name}\nAge: {self.age}\nWallet Amount: ${self.wallet}\n"

    def set_wallet(self, amount):
        self.wallet += amount

    def get_wallet(self):
        return self.wallet
