import json
from pathlib import Path

PROGRESS_FILE = Path(__file__).with_name("progress.json")


def load_progress():
    try:
        with PROGRESS_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        # Create the file automatically the first time the app runs.
        empty_progress = {}
        save_progress(empty_progress)
        return empty_progress
    except json.JSONDecodeError:
        print("Warning: progress.json was invalid. Starting with empty progress.")
        return {}


def save_progress(progress):
    with PROGRESS_FILE.open("w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def save_result(progress, player_name, result):
    if player_name not in progress:
        progress[player_name] = {"attempts": []}

    progress[player_name].setdefault("attempts", []).append(result)
    save_progress(progress)


def get_player_stats(progress, player_name):
    player_data = progress.get(player_name, {})
    attempts = player_data.get("attempts", [])
    stats = {}

    for result in attempts:
        deck_name = result["deck"]
        score = result["score"]
        total = result["total"]
        percentage = (score / total * 100) if total else 0

        if deck_name not in stats:
            stats[deck_name] = {
                "attempts": 0,
                "best_score": score,
                "best_total": total,
                "best_percentage": percentage
            }

        stats[deck_name]["attempts"] += 1

        if percentage > stats[deck_name]["best_percentage"]:
            stats[deck_name]["best_score"] = score
            stats[deck_name]["best_total"] = total
            stats[deck_name]["best_percentage"] = percentage

    return stats
