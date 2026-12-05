
import csv
from pathlib import Path

# Locate the project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FOLDER = BASE_DIR / "data"
TASKS_FILE = DATA_FOLDER / "tasks.csv"


def setup_database():
    DATA_FOLDER.mkdir(exist_ok=True)

    if not TASKS_FILE.exists():
        with open(TASKS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "title", "status"])


def get_tasks():
    setup_database()

    with open(TASKS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def add_task(title):
    setup_database()

    tasks = get_tasks()

    new_id = max(
        (int(task["id"]) for task in tasks),
        default=0
    ) + 1

    with open(TASKS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([new_id, title, "Pending"])

    return True
