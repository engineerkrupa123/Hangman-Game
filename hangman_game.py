import random

# List of words for the game
words = ["python", "computer", "program", "hangman", "student", "college"]

# Choose a random word
word = random.choice(words)

guessed = ["_"] * len(word)
attempts = 7  # number of chances

print("Welcome to Hangman!")
print("Guess the word!")

while attempts > 0:
    print("\nWord:", " ".join(guessed))
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    # Check if letter in word
    if guess in word:
        print("Good guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        print("Wrong guess!")
        attempts -= 1

    # Check if word completed
    if "_" not in guessed:
        print("\nYou WON! The word was:", word)
        break

# If attempts finished
if attempts == 0:
    print("\nYou LOST! The word was:", word)
