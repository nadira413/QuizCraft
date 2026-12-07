
import requests
import random
import html

from models import Question


API_URL = "https://opentdb.com/api.php"


def fetch_questions(amount, difficulty=None):
    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty and difficulty != "any":
        params["difficulty"] = difficulty

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if data.get("response_code") != 0:
            print("The API could not provide questions.")
            return []

        questions = []

        for item in data["results"]:
            question_text = html.unescape(item["question"])
            correct_answer = html.unescape(item["correct_answer"])

            choices = [
                html.unescape(answer)
                for answer in item["incorrect_answers"]
            ]

            choices.append(correct_answer)
            random.shuffle(choices)

            questions.append(
                Question(
                    question_text,
                    correct_answer,
                    choices
                )
            )

        return questions

    except requests.exceptions.Timeout:
        print("The request timed out. Please try again.")
    except requests.exceptions.RequestException:
        print("Could not connect to the online quiz. Check your internet.")
    except (ValueError, KeyError, TypeError):
        print("The API returned invalid question data.")

    return []
