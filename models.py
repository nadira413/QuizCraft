import random
from datetime import datetime


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = str(answer).strip()
        self.choices = choices or []

    def check(self, user_answer):
        submitted = str(user_answer).strip()

        if self.choices:
            # The correct answer can be stored as a letter (A/B/C/D)
            # or as the full option text.
            correct = self.answer.strip()
            if len(submitted) == 1 and submitted.upper() in "ABCD":
                index = ord(submitted.upper()) - ord("A")
                if index < len(self.choices):
                    submitted = self.choices[index]

            if len(correct) == 1 and correct.upper() in "ABCD":
                index = ord(correct.upper()) - ord("A")
                if index < len(self.choices):
                    correct = self.choices[index]

            return submitted.casefold() == correct.casefold()

        return submitted.casefold() == self.answer.casefold()


class Deck:
    def __init__(self, data):
        self.name = data["name"]
        self.questions = [
            Question(
                item["text"],
                item["answer"],
                item.get("choices")
            )
            for item in data["questions"]
        ]

    def __len__(self):
        return len(self.questions)


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    def run(self):
        questions = self.deck.questions.copy()
        random.shuffle(questions)
        score = 0

        print(f"\n===== {self.deck.name} QUIZ =====")
        print(f"There are {len(questions)} questions. Good luck!\n")

        for number, question in enumerate(questions, start=1):
            print(f"Question {number}: {question.text}")

            if question.choices:
                for index, option in enumerate(question.choices):
                    letter = chr(ord("A") + index)
                    print(f"{letter}) {option}")
                answer = input("Your answer (A/B/C/D): ")
            else:
                answer = input("Your answer: ")

            if question.check(answer):
                print("Correct!\n")
                score += 1
            else:
                print(f"Incorrect. Correct answer: {question.answer}\n")

        return {
            "deck": self.deck.name,
            "score": score,
            "total": len(questions),
            "date": datetime.now().isoformat(timespec="seconds")
        }
