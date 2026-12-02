import random

secret = random.randint(1, 100)
tries = 0

print("Guess the number between 1 and 100!")

while True:
    guess = int(input("Your guess: "))
    tries = tries + 1

    if guess < secret:
        print("Too low, try again.")
    elif guess > secret:
        print("Too high, try again.")
    else:
        print("Correct! You got it in", tries, "tries.")
        break