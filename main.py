import random

# A list of words to choose from
words = ["python", "hangman", "computer", "programming", "developer"]

# Select a random word from the list
chosen_word = random.choice(words)
word_length = len(chosen_word)

# Game variables
guesses = []  # To store guessed letters
incorrect_guesses_left = 6
game_over = False

# Display the initial state
print("Welcome to Hangman! 🎮")
print(f"The word has {word_length} letters.")

# Main game loop
while not game_over:
    # Display the current state of the word
    display_word = ""
    for letter in chosen_word:
        if letter in guesses:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\n" + display_word)
    print(f"Incorrect guesses left: {incorrect_guesses_left}")
    print(f"Guessed letters: {', '.join(guesses)}")

    # Check for win condition
    if "_" not in display_word:
        print("\n🎉 Congratulations, you won!")
        game_over = True
        continue

    # Get player's guess
    guess = input("Guess a letter: ").lower()

    # Input validation
    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single letter.")
        continue
    
    if guess in guesses:
        print("You already guessed that letter.")
        continue

    # Add the guess to the list
    guesses.append(guess)

    # Check the guess
    if guess in chosen_word:
        print("Correct guess! 👍")
    else:
        incorrect_guesses_left -= 1
        print("Incorrect guess! 👎")
        if incorrect_guesses_left == 0:
            print("\nGame over, you lost! 💀")
            print(f"The word was: {chosen_word}")
            game_over = True