import random

# ─── Word list ────────────────────────────────────────────────────────────────
WORDS = ["python", "algorithm", "keyboard", "variable", "function"]

# ─── Gallows art (0 = safe, 6 = game over) ───────────────────────────────────
STAGES = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========="""
]

MAX_WRONG = 6


def display_word(word, guessed):
    """Return the word with unguessed letters shown as underscores."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play():
    word = random.choice(WORDS)
    all_guessed = set()   # FIX 3: single set tracks ALL guesses
    wrong = 0             # FIX 4: simple integer counter for wrong guesses

    print("\n" + "=" * 40)
    print("       W E L C O M E  T O  H A N G M A N")
    print("=" * 40)
    print(f"  The word has {len(word)} letters. Good luck!\n")

    while True:
        # ── Draw current state ──
        print(STAGES[wrong])
        print(f"\n  {display_word(word, all_guessed)}\n")

        wrong_letters = [l for l in all_guessed if l not in word]
        print(f"  Wrong guesses ({wrong}/{MAX_WRONG}): "
              f"{', '.join(sorted(wrong_letters)) if wrong_letters else 'none'}")
        print(f"  Remaining attempts: {MAX_WRONG - wrong}\n")

        # ── Get input ──
        guess = input("  Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("  Please enter a single letter.\n")
            continue

        if guess in all_guessed:    # FIX 3: one check, one container
            print(f"  You already guessed '{guess}'. Try another.\n")
            continue

        all_guessed.add(guess)

        # ── Evaluate guess ──
        if guess in word:
            print(f"  Nice! '{guess}' is in the word.\n")
        else:
            wrong += 1              # FIX 4: increment the integer
            print(f"  '{guess}' is not in the word.\n")

        # FIX 2: win/loss checked RIGHT AFTER the guess, not at top of loop
        if all(letter in all_guessed for letter in word):
            print(STAGES[wrong])
            print(f"\n  {display_word(word, all_guessed)}\n")
            print(f"  ** You won! The word was '{word}'. **")
            break

        if wrong >= MAX_WRONG:
            print(STAGES[wrong])
            print(f"\n  ** Game over! The word was '{word}'. **")
            break

    # FIX 1: loop instead of recursion for play-again
    again = input("\n  Play again? (y/n): ").strip().lower()
    if again == "y":
        play_loop()


def play_loop():
    """Entry point that loops games without recursion."""
    while True:
        word = random.choice(WORDS)
        all_guessed = set()
        wrong = 0

        print("\n" + "=" * 40)
        print("       W E L C O M E  T O  H A N G M A N")
        print("=" * 40)
        print(f"  The word has {len(word)} letters. Good luck!\n")

        while True:
            print(STAGES[wrong])
            print(f"\n  {display_word(word, all_guessed)}\n")

            wrong_letters = [l for l in all_guessed if l not in word]
            print(f"  Wrong guesses ({wrong}/{MAX_WRONG}): "
                  f"{', '.join(sorted(wrong_letters)) if wrong_letters else 'none'}")
            print(f"  Remaining attempts: {MAX_WRONG - wrong}\n")

            guess = input("  Guess a letter: ").strip().lower()

            if len(guess) != 1 or not guess.isalpha():
                print("  Please enter a single letter.\n")
                continue

            if guess in all_guessed:
                print(f"  You already guessed '{guess}'. Try another.\n")
                continue

            all_guessed.add(guess)

            if guess in word:
                print(f"  Nice! '{guess}' is in the word.\n")
            else:
                wrong += 1
                print(f"  '{guess}' is not in the word.\n")

            if all(letter in all_guessed for letter in word):
                print(STAGES[wrong])
                print(f"\n  {display_word(word, all_guessed)}\n")
                print(f"  ** You won! The word was '{word}'. **")
                break

            if wrong >= MAX_WRONG:
                print(STAGES[wrong])
                print(f"\n  ** Game over! The word was '{word}'. **")
                break

        again = input("\n  Play again? (y/n): ").strip().lower()
        if again != "y":
            print("\n  Thanks for playing! Goodbye.\n")
            break


if __name__ == "__main__":
    play_loop()
