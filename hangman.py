import random

# Word list
words = ["apple", "tiger", "chair", "robot", "beach"]

# Choose random word
chosen_word = random.choice(words)

# Create hidden display
display = []

for letter in chosen_word:
    display.append("_")

# Lives
lives = 6

# Store guessed letters
guessed_letters = []

print("Welcome to Hangman!")

# Game loop
while lives > 0:

    print("\nWord:", " ".join(display))

    # User input
    guess = input("Guess a letter: ").lower()

    # Check repeated guess
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    # Save guessed letter
    guessed_letters.append(guess)

    # Correct guess
    if guess in chosen_word:

        for position in range(len(chosen_word)):

            if chosen_word[position] == guess:
                display[position] = guess

        print("Correct!")

    # Wrong guess
    else:
        lives -= 1
        print("Wrong guess!")
        print("Lives left:", lives)

    # Win check
    if "_" not in display:
        print("\nYou win!")
        print("The word was:", chosen_word)
        break

# Lose check
if lives == 0:
    print("\nYou lose!")
    print("The word was:", chosen_word)