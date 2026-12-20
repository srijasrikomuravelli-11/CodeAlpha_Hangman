
import random

# List of 5 predefined words
words = ["apple", "mango", "tiger", "chair", "plant"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
incorrect_guesses = 0
max_guesses = 6

print("WELCOME TO HANGMAN GAME!")
print("Guess the hidden word.")

# Game loop
while incorrect_guesses < max_guesses and not all(letter in guessed_letters for letter in secret_word):

    # Display the word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses:", incorrect_guesses, "/", max_guesses)

    # Get player's guess
    guess = input("Enter a letter: ").lower().strip()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")

    elif guess in guessed_letters:
        print("You already guessed that letter.")

    else:
        guessed_letters.append(guess)

        # Check the guess
        if guess in secret_word:
            print("Correct guess!")

        else:
            incorrect_guesses += 1
            print("Wrong guess!")

# Display final result
if all(letter in guessed_letters for letter in secret_word):
    print("\nCongratulations! You won!")
    print("The word was:", secret_word)

else:
    print("\nGame Over! You lost.")
    print("The correct word was:", secret_word)
