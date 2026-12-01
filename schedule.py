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
    def get_section(self, subject, catalog, section):
        key = (
            subject.strip().upper(),
            catalog.strip(),
            section.strip().upper()
        )

        return self._entries.get(key)
    def search(self, subject="", catalog="", section="", instructor=""):
        subject = subject.strip().upper()
        catalog = catalog.strip()
        section = section.strip().upper()
        instructor = instructor.strip().casefold()

        if not any((subject, catalog, section, instructor)):
            raise ValueError("Enter at least one search criterion.")

        results = []

        for key, item in self._entries.items():
            surname = item.instructor.split(",")[0].strip().casefold()

            if subject and key[0] != subject:
                continue

            if catalog and key[1] != catalog:
                continue

            if section and key[2] != section:
                continue

            if instructor and surname != instructor:
                continue

            results.append(item)

        return sorted(results, key=lambda item: item.get_key())