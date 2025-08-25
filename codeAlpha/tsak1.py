import random

# Step 1: Predefined words
words = ["apple", "banana", "orange", "grapes", "mango"]

# Step 2: Choose a random word
word = random.choice(words)
word_letters = list(word)  # convert word into list of letters
guessed = ["_"] * len(word)  # underscores for display
wrong_guesses = 0
max_guesses = 6

print("🎮 Welcome to Hangman Game!")
print("Guess the word: ", " ".join(guessed))

# Step 3: Game loop
while wrong_guesses < max_guesses and "_" in guessed:
    guess = input("\nEnter a letter: ").lower()

    if guess in word_letters:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
        print(" Correct! ", " ".join(guessed))
    else:
        wrong_guesses += 1
        print(f" Wrong guess! You have {max_guesses - wrong_guesses} tries left.")
        print(" ".join(guessed))

# Step 4: Check result
if "_" not in guessed:
    print(" Congratulations! You guessed the word:", word)
else:
    print(" Game Over! The word was:", word)
