import random
number = random.randint(1,100)
guess = 0
while guess != number:
# for x in range(5):
    guess = int(input("Enter Guess:"))
    if(guess<number):
        print("Guess Higher")
    elif(guess>number):
        print("Guess lower")
    else:
        print("You Won!!!")