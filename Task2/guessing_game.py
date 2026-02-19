import random

print("🎯 Welcome to the Guessing Game!")
print("I have selected a number between 1 and 100.")
print("Try to guess it!\n")

# Step 1: Generate random number
secret_number = random.randint(1, 100)

attempts = 0
guess = None

# Step 2: Loop until guessed correctly
while guess != secret_number:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.\n")
    elif guess > secret_number:
        print("Too high! Try again.\n")
    else:
        print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
