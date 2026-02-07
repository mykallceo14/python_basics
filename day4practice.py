#real life example of break and continue loop control
#guessing game

secret = 7
guess = 0
while guess != secret:
    guess = int(input("Guess a number: "))
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print("You won")