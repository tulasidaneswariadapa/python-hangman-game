import random

# List of predefined words
words = ["python", "java", "apple", "school", "computer"]

# Select a random word
word = random.choice(words)

# Initialize variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

# Game loop
while incorrect_guesses < max_attempts:

    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
        print("Remaining chances:", max_attempts - incorrect_guesses)

    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You won!")
        print("The word is:", word)
        break

if incorrect_guesses == max_attempts:
    print("\nGame Over! You lost.")
    print("The correct word was:", word)