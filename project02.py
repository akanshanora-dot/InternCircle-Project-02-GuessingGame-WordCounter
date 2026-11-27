
import random
from pathlib import Path


def number_guessing_game():
    print("\n--- Number Guessing Game ---")
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))

            if not 1 <= guess <= 100:
                print("Please enter a number from 1 to 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Correct! You won in {attempts} attempts.")
                break

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def word_counter():
    print("\n--- File-Based Word Counter ---")
    filename = input("Enter the text filename (example: sample.txt): ")
    file_path = Path(filename)

    try:
        text = file_path.read_text(encoding="utf-8")
        words = text.split()

        print("Total words:", len(words))
        print("Total characters:", len(text))
        print("Total lines:", len(text.splitlines()))

    except FileNotFoundError:
        print("File not found. Please check the filename.")
    except OSError:
        print("Could not read the file.")


while True:
    print("\n===== PROJECT 02 =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Enter 1, 2, or 3.")
