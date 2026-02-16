import random

def play_hangman():
    print(" Welcome to Hangman!")

    # Word list 
    words = [
        "python", "computer", "programming",
        "hangman", "developer", "keyboard",
        "algorithm", "function", "variable"
    ]

    #  random word
    secret_word = random.choice(words)
    guessed_letters = []
    failed_attempts = 0
    max_attempts = 6

    # Create display word 
    display_word = ["_"] * len(secret_word)

    while failed_attempts < max_attempts and "_" in display_word:
        print("\nWord: ", " ".join(display_word))
        print(f"Failed attempts: {failed_attempts}/{max_attempts}")
        print("Guessed letters:", ", ".join(guessed_letters))

        try:
            guess = input("Guess a letter: ").lower()

            # Input validation
            if len(guess) != 1 or not guess.isalpha():
                raise ValueError("Please enter a single valid letter.")

            if guess in guessed_letters:
                raise ValueError("You already guessed that letter.")

        except ValueError as e:
            print("Invalid input:", e)
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(" Correct guess!")
            for index, letter in enumerate(secret_word):
                if letter == guess:
                    display_word[index] = guess
        else:
            print(" Wrong guess!")
            failed_attempts += 1

    # Game result
    if "_" not in display_word:
        print("\n Congratulations! You guessed the word:", secret_word)
    else:
        print("\n You Lost! The word was:", secret_word)

# Run the game
play_hangman()
