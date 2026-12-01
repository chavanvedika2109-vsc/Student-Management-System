import random

number = random.randint(1,10)

print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 10")

guess = int(input("Enter your guess:"))

if guess == number:
    print("Congratulations! You Won!")
else:
    print("Wrong Guess!")
    print("The Correct number was:",number)
