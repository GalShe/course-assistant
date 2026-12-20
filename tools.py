
import json
from pathlib import Path
from datetime import date, timedelta

DATA_DIR = Path(__file__).parent / "data"

def get_today() -> str:
    """returns current day date , use when the current date is needed."""
    return str(date.today())


def get_courses() -> list | str:
    """Returns the list of courses. Use when the user wants to see their courses."""
    try:
        with open(DATA_DIR / "courses.json", "r", encoding="utf-8") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError):
        return "Error: Could not read courses."





def get_assignments(course_name: str) -> list | str:
    """Returns assignments for a specific course.
    Use when the user asks about course assignments."""
    try:
        with open(DATA_DIR / "assignments.json", "r", encoding="utf-8") as file:
            assignments = json.load(file)
        result = []
        for assignment in assignments:
            if assignment["course"] == course_name:
                result.append(assignment)
        return result

    except (OSError, json.JSONDecodeError):
        return "Error: Could not read assignments."



def get_upcoming_deadlines(days: int) -> list | str:
    """Returns assignments due within the given number of days.
    Use when the user asks about upcoming deadlines."""
    try:
        with open(DATA_DIR / "assignments.json", "r", encoding="utf-8") as file:
            assignments = json.load(file)
        today = date.today()
        end_date = today + timedelta(days=days)
        result = []
        for assignment in assignments:
            due_date = date.fromisoformat(assignment["due"])

            if today <= due_date <= end_date:
                result.append(assignment)

        return result

    except (OSError, ValueError):
        return "Error: Could not read upcoming deadlines."