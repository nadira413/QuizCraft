
import json
from pathlib import Path

from models import Deck, QuizSession
from storage import load_progress, save_result, get_player_stats
from api import fetch_questions


DECKS_FILE = Path(__file__).with_name("decks.json")


def load_decks():
    with DECKS_FILE.open("r", encoding="utf-8") as file:
        return [Deck(data) for data in json.load(file)]


def save_deck(deck):
    with DECKS_FILE.open("r", encoding="utf-8") as file:
        deck_data = json.load(file)

    deck_data.append({
        "name": deck.name,
        "questions": [
            {
                "text": question.text,
                "answer": question.answer,
                "choices": question.choices
            }
            for question in deck.questions
        ]
    })

    with DECKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(deck_data, file, indent=4, ensure_ascii=False)

    print(f"Deck '{deck.name}' saved successfully!")


def choose_deck(decks):
    print("\nAvailable decks:")
    for number, deck in enumerate(decks, start=1):
        print(f"{number}. {deck.name}")

    while True:
        choice = input("Choose a deck number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(decks):
            return decks[int(choice) - 1]
        print("Please enter a valid deck number.")


def show_stats(player_name, progress):
    stats = get_player_stats(progress, player_name)

    print(f"\n--- {player_name}'s statistics ---")

    if not stats:
        print("You haven't completed any quizzes yet.")
        return

    for deck_name, details in stats.items():
        print(f"\n{deck_name}")
        print(f"Attempts: {details['attempts']}")
        print(
            f"Best score: {details['best_score']}/"
            f"{details['best_total']} "
            f"({details['best_percentage']:.1f}%)"
        )


def online_quiz(decks, progress, player_name):
    print("\n===== ONLINE QUIZ =====")

    while True:
        amount = input("How many questions? (5-20): ").strip()
        if amount.isdigit() and 5 <= int(amount) <= 20:
            amount = int(amount)
            break
        print("Please enter a number between 5 and 20.")

    print("\nChoose difficulty:")
    print("1. Any")
    print("2. Easy")
    print("3. Medium")
    print("4. Hard")

    difficulty_options = {
        "1": "any",
        "2": "easy",
        "3": "medium",
        "4": "hard"
    }

    while True:
        choice = input("Enter difficulty (1-4): ").strip()
        if choice in difficulty_options:
            difficulty = difficulty_options[choice]
            break
        print("Please enter a valid choice.")

    questions = fetch_questions(amount, difficulty)

    if not questions:
        print("\nOnline quiz unavailable.")
        print("You can still play your saved offline decks.")
        return

    online_deck = Deck({
        "name": f"Online Quiz ({difficulty.title()})",
        "questions": [
            {
                "text": question.text,
                "answer": question.answer,
                "choices": question.choices
            }
            for question in questions
        ]
    })

    session = QuizSession(online_deck)
    result = session.run()

    save_result(progress, player_name, result)

    print(
        f"\nOnline result saved! You scored "
        f"{result['score']}/{result['total']}."
    )

    save_choice = input(
        "\nWould you like to save these questions as a permanent deck? (y/n): "
    ).strip().lower()

    if save_choice == "y":
        deck_name = input("Enter a name for this deck: ").strip()

        if deck_name:
            online_deck.name = deck_name
            save_deck(online_deck)
            decks.append(online_deck)
        else:
            print("Deck name cannot be empty. Deck not saved.")


def main():
    print("===== PYTHON QUIZ GAME =====")

    player_name = input("Enter your name: ").strip()

    while not player_name:
        player_name = input("Name cannot be empty. Enter your name: ").strip()

    progress = load_progress()
    decks = load_decks()
    selected_deck = decks[0]

    while True:
        print("\n===== MAIN MENU =====")
        print(f"Player: {player_name}")
        print(f"Selected deck: {selected_deck.name}")
        print("1. Choose deck")
        print("2. Play saved quiz")
        print("3. View my stats")
        print("4. Online quiz")
        print("5. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            selected_deck = choose_deck(decks)

        elif choice == "2":
            session = QuizSession(selected_deck)
            result = session.run()
            save_result(progress, player_name, result)

            print(
                f"\nResult saved! You scored "
                f"{result['score']}/{result['total']}."
            )

        elif choice == "3":
            progress = load_progress()
            show_stats(player_name, progress)

        elif choice == "4":
            online_quiz(decks, progress, player_name)

        elif choice == "5":
            print("Thanks for playing. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()
