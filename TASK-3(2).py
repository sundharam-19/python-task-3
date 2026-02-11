import random

# Predefined list of words
WORDS = ["python", "javascript", "java", "automation", "pytest", "guvi", "selenium"]

def scramble_word(word):
    #Return a scrambled version of the given word
    letters = list(word)
    random.shuffle(letters) #convert unscrambled word to scrambled word
    return ''.join(letters) #join the shuffle word

def play_game():
    # Pick a random word from the list
    original_word = random.choice(WORDS) #choosing a word from given list in randomly
    scrambled = scramble_word(original_word)

    print("Welcome to the Scramble Unscramble Game!")
    print(f"Scrambled word: {scrambled}")

    # Number of allowed attempts
    max_attempts = 5

    for attempt in range(0, max_attempts * 5):
        guess = input(f"Attempt - Your guess: ").strip().lower()

        # Input validation
        if not guess.isalpha():
            print("Invalid input. Please enter letters only.")
            continue

        if guess == original_word:
            print("Yes Correct! You unscrambled the word!")
            break
        else:
            print("Wrong guess.")
            if attempt < max_attempts:
                print("Try again!")
    else:
        # This else runs if the loop completes without a break
        print(f"Out of attempts! The correct word was: {original_word}")

if __name__ == "__main__":
    play_game()