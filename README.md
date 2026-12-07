# QuizCraft – Flashcard & Quiz Trainer

QuizCraft is a Python-based flashcard and quiz application that helps users practise questions, test their knowledge, track quiz performance, and save their own quiz decks.

## Features

### 1. Saved Quiz Decks
- Choose from available quiz decks.
- Play quizzes using saved questions.
- Supports multiple-choice and text-based questions.
- Questions are shuffled during each quiz.

### 2. Online Quiz Integration
- Fetches questions from the **Open Trivia Database (OpenTDB)** API.
- Allows users to choose the number of questions.
- Supports Easy, Medium, Hard, and Any difficulty.
- Displays multiple-choice questions with shuffled answer options.
- Decodes HTML entities for readable questions and answers.

### 3. Deck Management
- Save online quiz questions as permanent decks.
- Store decks in `decks.json`.
- Reuse saved online questions in future sessions.

### 4. Progress Tracking
- Saves quiz results in `progress.json`.
- Tracks quiz attempts.
- Displays the best score and percentage for each deck.

### 5. Error Handling
- Handles API connection errors.
- Handles request timeouts.
- Handles invalid API responses.
- Allows users to continue playing saved offline decks when the online API is unavailable.

## Technologies Used

- Python 3
- Requests
- JSON
- Open Trivia Database API
- Git and GitHub

## Project Structure

```text
python-quiz-game/
│
├── main.py          # Main application and menu
├── models.py        # Question, Deck and QuizSession classes
├── storage.py       # Progress and score management
├── api.py           # Open Trivia Database API integration
├── decks.json       # Saved quiz decks
├── progress.json    # Player quiz history and statistics
└── README.md        # Project documentation
```

## Installation and Setup
### 1. Navigate to the project folder

```bash
cd python-quiz-game
```

### 2. Install the required package

```bash
python3 -m pip install requests
```

### 3. Run the application

```bash
python3 main.py
```

## How to Use

1. Enter your player name.
2. Choose a saved quiz deck or start an online quiz.
3. Select the number of questions.
4. Choose the difficulty level.
5. Answer the questions.
6. View your quiz score.
7. Save online questions as a permanent deck if desired.
8. View your quiz statistics from the main menu.

## API Used

**Open Trivia Database (OpenTDB)**

API endpoint:

https://opentdb.com/api.php

The application uses the API to retrieve multiple-choice trivia questions in JSON format.

## Learning Outcomes

Through this project, I practised:

- Working with external APIs using Python Requests.
- Handling JSON responses.
- Implementing exception handling.
- Working with classes and object-oriented programming.
- Managing persistent data using JSON files.
- Building reusable functions and modules.
- Integrating online functionality into an existing Python application.

## Future Improvements

- Add quiz categories.
- Add a graphical user interface.
- Add more question formats.
- Improve player performance analytics.

---

**Developed as part of the SkillMe Python Internship – Week 3 Project.**
