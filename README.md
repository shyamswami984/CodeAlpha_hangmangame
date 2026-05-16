# 🎯 Hangman — Python Console Game

A clean, terminal-based Hangman game built with core Python concepts. Guess the hidden word one letter at a time before the figure is complete — you get 6 chances.

---

## About the Project

This is a simple command-line Hangman game written in Python. It was built as part of an internship task to demonstrate fundamental programming concepts including loops, conditionals, string manipulation, and working with lists and sets. No external libraries are needed — it runs entirely on Python's standard library.

---

## How to Play

A random word is chosen at the start of each game and displayed as underscores. Type a single letter and press Enter to make a guess. If the letter is in the word, it gets revealed in its correct position. If not, a new body part is added to the gallows. You have 6 wrong guesses before the game ends. Guess all the letters correctly before that to win. After each game you can choose to play again or quit.

---

## Concepts Used

| Concept | Where it's used |
|---|---|
| `random` module | Picking a random word each game |
| `while` loop | Main game loop and play-again loop |
| `if-else` statements | Evaluating correct vs wrong guesses |
| Strings | Displaying the word and handling input |
| Lists and Sets | Tracking guessed letters |
| Functions | Separating display logic from game logic |
| f-strings | Formatted output messages |

---

## Prerequisites

Python 3.7 or higher is required. No third-party packages need to be installed.

---

## How to Run

Clone the repository, navigate into the project folder, and run the main Python file using the command `python hangman.py` in your terminal.

---

## Customisation

To use your own words, open the file and edit the WORDS list near the top. Words should be lowercase, contain only letters, and ideally be between 4 and 12 characters for the best gameplay experience.

---

## License

This project is open source and available under the MIT License.

---

## Author

**Shyam**

Built as an internship task to demonstrate core Python programming concepts. Feel free to fork and star the repo if you found it useful!
