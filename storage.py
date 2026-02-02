import json
import os


class Storage:
    def __init__(self, filename="students.json"):
        self.filename = filename

    def load_data(self):
        # If file doesn't exist yet, return empty list
        if not os.path.exists(self.filename):
            return []

        # If file exists but is empty/broken, return empty list safely
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, ValueError):
            return []

    def save_data(self, students_list):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(students_list, f, indent=2)