#import the random module header file
import random

# getting value from the user & stored in variables
print("\n Welcome to the Number Guessing Game")
lower = int(input("Enter the lower limit: "))
upper = int(input("Enter the upper limit: "))

#conditions checking here
if lower < upper :
        print("I have selected a number between",lower,"and",upper)

#computer selects a random number
secret_number = random.randint(lower, upper)
attempts = 0

#loop conditions checking here
while True :
    try :
        guess = int(input("Enter the guessing number: "))
    except ValueError :
        print("please enter integer only")
        continue
    attempts += 1
    if guess < secret_number :
        print("The number is too low, please enter correct number")
    elif guess > secret_number :
        print("The number is too high, please enter correct number")
    else :
        print("Your guessing number is correct, welcome to the game")
        break