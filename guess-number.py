import random

chosen_number = random.randint(1, 20)
print("I chose between 1 and 20 a number. Guess it")

while True:
    guess = int(input("Your guess: "))
    if guess < chosen_number :
        print("Tell a bigger number.")
    elif guess > chosen_number :
        print("Tell a little number.")
    else:
        print("Congratulations. You found it")
        break