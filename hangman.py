import random

# Predefined list of words
words = ['apple', 'banana', 'grape', 'orange', 'kiwi']

# Function to start the game
def hangman():
    # Randomly choose a word from the list
    word = random.choice(words)
    word_length = len(word)
    
    # Initialize variables
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect_guesses = 6
    
    # Display the initial state (blank word)
    display_word = ['_'] * word_length
    print("Welcome to Hangman!")
    
    # Game loop
    while incorrect_guesses < max_incorrect_guesses:
        print("\nCurrent word: ", " ".join(display_word))
        print(f"Incorrect guesses left: {max_incorrect_guesses - incorrect_guesses}")
        print("Guessed letters: ", ", ".join(guessed_letters))
        
        # Get player's guess
        guess = input("Guess a letter: ").lower()
        
        # Check for valid input (single letter)
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a valid single letter.")
            continue
        
        # Check if the letter was already guessed
        if guess in guessed_letters:
            print("You've already guessed that letter. Try again.")
            continue
        
        # Add guessed letter to the list
        guessed_letters.append(guess)
        
        # Check if the guessed letter is in the word
        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
            
            # Update display word with correctly guessed letter
            for i in range(word_length):
                if word[i] == guess:
                    display_word[i] = guess
        else:
            incorrect_guesses += 1
            print(f"Oops! '{guess}' is not in the word.")
        
        # Check if the player has won
        if '_' not in display_word:
            print("\nCongratulations! You've guessed the word:", word)
            break
    
    # If the player runs out of guesses, they lose
    if incorrect_guesses == max_incorrect_guesses:
        print(f"\nSorry, you've run out of guesses. The word was: {word}")

# Run the game
if __name__ == "__main__":
    hangman()
