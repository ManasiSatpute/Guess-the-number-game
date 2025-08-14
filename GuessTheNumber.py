import random
logo = '''
 / _ \_   _  ___  ___ ___  /__   \ |__   ___    /\ \ \_   _ _ __ ___ | |__   ___ _ __ 
 / /_\/ | | |/ _ \/ __/ __|   / /\/ '_ \ / _ \  /  \/ / | | | '_ ' _ \| '_ \ / _ \ '__|
/ /_\\| |_| |  __/\__ \__ \  / /  | | | |  __/ / /\  /| |_| | | | | | | |_) |  __/ |   
\____/ \__,_|\___||___/___/  \/   |_| |_|\___| \_\ \/  \__,_|_| |_| |_|_.__/ \___|_|    '''


print(logo,"\n"*2)

print("Welcome to the number guessing game!")

print("Wait... I am thinking of a number between 1 and 100...")
number = random.randint(1, 100)

difficulty = input("Choose your difficulty level 'easy' or 'hard': ").lower()


if difficulty == 'easy':
    attempts = 10
elif difficulty == 'hard':
    attempts = 5
else:
    print("Invalid choice! Defaulting to 'easy'.")
    attempts = 10

while attempts > 0:
    print(f"\nYou have {attempts} attempts remaining.")
    num = int(input("Enter your guess: "))

    if num == number:
        print("Oohooo! You got the correct number ")
        break
    elif num > number:
        print("Too high!")
    else:
        print("Too low!")

    attempts -= 1

if attempts == 0:
    print(f"Sorry, you ran out of attempts. The number was {number}.")
