import csv
from schedule_item import ScheduleItem


class Schedule:
    def __init__(self):
        self._entries = {}

    def add_entry(self, item):
        key = item.get_key()

        if key in self._entries:
            print(f"Warning: Duplicate key {key}. Skipping record.")
            return False

        self._entries[key] = item
        return True

    def get_all_entries(self):
        return sorted(
            self._entries.values(),
            key=lambda item: item.get_key()
        )
    def load_csv(self, path):
        required_fields = {
            "Subject", "Catalog", "Section",
            "Component", "Session", "Units",
            "TotEnrl", "CapEnrl", "Instructor"
        }

        try:
            with open(path, encoding="utf-8-sig", newline="") as file:
                reader = csv.DictReader(file)

                if not required_fields.issubset(reader.fieldnames or []):
                    print("Error: Missing required CSV columns.")
                    return False

                for row_number, row in enumerate(reader, start=2):
                    try:
                        item = ScheduleItem(
                            subject=row["Subject"],
                            catalog=row["Catalog"],
                            section=row["Section"],
                            component=row["Component"],
                            session=row["Session"],
                            units=int(row["Units"]),
                            tot_enrl=int(row["TotEnrl"]),
                            cap_enrl=int(row["CapEnrl"]),
                            instructor=row["Instructor"]
                        )

                        if not all(item.get_key()):
                            raise ValueError("Missing key field")

                        self.add_entry(item)

                    except (ValueError, TypeError, AttributeError) as error:
                        print(f"Warning: Skipping row {row_number}: {error}")

                return True

        except FileNotFoundError:
            print(f"Error: File '{path}' not found.")
            return False