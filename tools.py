
import json
from langchain_core.tools import tool

from pathlib import Path
from datetime import date, timedelta

DATA_DIR = Path(__file__).parent / "data"

@tool
def get_today() -> str:
    """Returns today's date. Use when you need the current date to understand a date the user mentioned."""
    return str(date.today())

@tool
def get_courses() -> list | str:
    """Returns the list of courses. Use when the user wants to see their courses."""
    try:
        with open(DATA_DIR / "courses.json", "r", encoding="utf-8") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError):
        return "Error: Could not read courses."




@tool
def get_assignments(course_name: str) -> list | str:
    """Returns assignments for a specific course.
    Use when the user asks about course assignments."""
    try:
        with open(DATA_DIR / "courses.json", "r", encoding="utf-8") as file:
            courses = json.load(file)

        matched_course = None

        for c in courses:
            if c["name"] == course_name:
                matched_course = c["name"]
                break

        if matched_course is None:
            return "Error: Course does not exist."

        with open(DATA_DIR / "assignments.json", "r", encoding="utf-8") as file:
            assignments = json.load(file)
        result = []
        for assignment in assignments:
            if assignment["course"] == course_name:
                result.append(assignment)
        return result

    except (OSError, json.JSONDecodeError):
        return "Error: Could not read assignments."


@tool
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
@tool
def add_course(name: str, lecturer: str, credits: int) -> str:
    """Adds a new course to the courses list.
    Use when the user wants to add a course."""
    file_path = DATA_DIR / "courses.json"
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            courses = json.load(file)

        if any(course["name"].strip().lower() == name.strip().lower() for course in courses):
            return f"Course '{name}' already exists."

        new_course = {
            "name": name,
            "lecturer": lecturer,
            "credits": credits,
        }
        courses.append(new_course)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(courses, file, indent=2, ensure_ascii=False)

        return f"Successfully added course '{name}'."

    except (OSError, json.JSONDecodeError):
        return "Error: Could not add course."

@tool
def add_assignment(course_name: str, title: str, due_date: str, weight: float) -> str:
    """Adds a new assignment to the assignments list.
    due_date should be in ISO format (YYYY-MM-DD).
    Use when the user wants to add an assignment."""
    file_path = DATA_DIR / "assignments.json"
    try:
        date.fromisoformat(due_date)  # Validates the date format for get_upcoming_deadlines

        with open(DATA_DIR / "courses.json", "r", encoding="utf-8") as file:
            courses = json.load(file)

        matched_course = None

        for c in courses:
            if c["name"] == course_name:
                matched_course = c["name"]
                break

        if matched_course is None:
            return "Error: Course does not exist."

        with open(file_path, "r", encoding="utf-8") as file:
            assignments = json.load(file)

        new_assignment = {
            "course": course_name,
            "title": title,
            "due": due_date,
            "weight": weight,
        }
        assignments.append(new_assignment)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(assignments, file, indent=2, ensure_ascii=False)

        return f"Successfully added assignment '{title}' for '{course_name}'."

    except ValueError:
        return "Error: due_date must be in YYYY-MM-DD format."
    except (OSError, json.JSONDecodeError):
        return "Error: Could not add assignment."
@tool
def add_note(course_name: str, note: str) -> str:
    """Adds a note for a specific course.
    Use when the user wants to save a note for a course."""
    file_path = DATA_DIR / "notes.json"
    try:
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                notes = json.load(file)
        except FileNotFoundError:
            notes = []


        new_note = {
            "course": course_name,
            "note": note,
        }
        notes.append(new_note)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(notes, file, indent=2, ensure_ascii=False)

        return f"Successfully added note for '{course_name}'."

    except (OSError, json.JSONDecodeError):
        return "Error: Could not add note."
