# Python Quiz Game — Week 2

A beginner-friendly command-line quiz app built with Python. It supports separate question decks, multiple-choice questions, and saved player statistics.

## Files

- `main.py` — player name, menu, and app flow
- `models.py` — `Question`, `Deck`, and `QuizSession` classes
- `storage.py` — loading and saving player progress
- `decks.json` — quiz questions organised into decks
- `progress.json` — automatically stores each player's attempts

## Requirements

- Python 3
- No external packages required

## Run the app

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python3 main.py
   ```

4. Enter a player name, choose a deck, and play.
5. Choose **View my stats** to see attempts and best scores.

Progress is saved automatically in `progress.json`. Different player names have separate histories.

## Add questions

Open `decks.json`. Each deck has a `name` and a `questions` list. A typed-answer question uses `text` and `answer`:

```json
{
  "text": "What does CPU stand for?",
  "answer": "Central Processing Unit"
}
```

A multiple-choice question also has a `choices` list. Store the correct answer as its letter:

```json
{
  "text": "Which SQL command retrieves data?",
  "answer": "B",
  "choices": ["INSERT", "SELECT", "UPDATE", "DELETE"]
}
```

The correct letter corresponds to the option position: A is the first option, B is the second, and so on.
