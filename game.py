from random import randint

def play():
    secret_number = randint(1, 100)
    attempts = 0
    guess = ""

    while True:
        guess = int(input("Entrez un nombre > "))
        attempts+=1
        if guess < secret_number: print("C'est plus.")
        if guess > secret_number: print("C'est moins.")
        if guess == secret_number:
            print(f"Bravo vous avez trouver. ({attempts} essais)")
            playAgain()
            break

def playAgain():
    answer = input("Vous voulez rejouer ? [Y/N] > ")
    if answer == "Y": play()

play()
