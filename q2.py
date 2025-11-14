# Question 2 – Guess the Secret Number
# Set a secret number.
# Ask the user to guess the number until they get it right.

secret_number = 7
guess = int(input("Guess the number: "))

while guess != secret_number:
    print("Wrong, try again.")
    guess = int(input("Guess the number: "))
print("Correct!")

    