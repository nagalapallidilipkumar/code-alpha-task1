import random

# List of words for the game
words = ["python", "programming", "hangman", "developer", "computer", "keyboard"]

# Choose a random word
word = random.choice(words)
guessed_word = ["_"] * len(word)
attempts = 6  # Number of wrong attempts allowed
guessed_letters = []

print("🎮 Welcome to Hangman!")
print("Guess the word:", " ".join(guessed_word))

while attempts > 0 and "_" in guessed_word:
    guess = input("\nEnter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!")
        for i, letter in enumerate(word):
            if letter == guess:
                guessed_word[i] = guess
    else:
        attempts -= 1
        print(f"❌ Wrong guess! Attempts left: {attempts}")

    print("Word:", " ".join(guessed_word))
    print("Guessed letters:", ", ".join(guessed_letters))

# Final result
if "_" not in guessed_word:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n😢 Game Over! The word was:", word)