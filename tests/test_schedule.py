import unittest
import tempfile
from pathlib import Path
from schedule import Schedule
from schedule_item import ScheduleItem


class TestSchedule(unittest.TestCase):

    def setUp(self):
        self.schedule = Schedule()

        self.item1 = ScheduleItem(
            "BIO", "141", "D01", "LEC", "8W1",
            4, 20, 25, "Smith, John"
        )

        self.item2 = ScheduleItem(
            "BIO", "141", "D02", "LEC", "8W1",
            4, 18, 25, "Jones, Mary"
        )

        self.item3 = ScheduleItem(
            "CSC", "223", "D01", "LEC", "8W1",
            3, 15, 20, "Smith, John"
        )

        self.schedule.add_entry(self.item1)
        self.schedule.add_entry(self.item2)
        self.schedule.add_entry(self.item3)

    def test_composite_key(self):
        self.assertEqual(
            self.item1.get_key(),
            ("BIO", "141", "D01")
        )

    def test_exact_lookup(self):
        self.assertEqual(
            self.schedule.get_section("BIO", "141", "D01"),
            self.item1
        )

    def test_missing_section(self):
        self.assertIsNone(
            self.schedule.get_section("BIO", "999", "D01")
        )

    def test_normalized_lookup(self):
        self.assertEqual(
            self.schedule.get_section(" bio ", "141", "d01"),
            self.item1
        )

    def test_subject_search(self):
        self.assertEqual(
            self.schedule.search(subject="BIO"),
            [self.item1, self.item2]
        )

    def test_subject_catalog_search(self):
        self.assertEqual(
            self.schedule.search(subject="BIO", catalog="141"),
            [self.item1, self.item2]
        )

    def test_section_search(self):
        self.assertEqual(
            self.schedule.search(section="D01"),
            [self.item1, self.item3]
        )

    def test_instructor_search(self):
        self.assertEqual(
            self.schedule.search(instructor="smith"),
            [self.item1, self.item3]
        )

    def test_combined_search(self):
        self.assertEqual(
            self.schedule.search(
                subject="BIO", instructor="Smith"
            ),
            [self.item1]
        )

    def test_no_matches(self):
        self.assertEqual(
            self.schedule.search(subject="XYZ"),
            []
        )

    def test_empty_search(self):
        with self.assertRaises(ValueError):
            self.schedule.search()

    def test_duplicate_key(self):
        self.assertFalse(
            self.schedule.add_entry(self.item1)
        )
        self.assertEqual(
            len(self.schedule.get_all_entries()), 3
        )

    def test_csv_loading(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.csv"

            path.write_text(
                "Subject,Catalog,Section,Component,Session,"
                "Units,TotEnrl,CapEnrl,Instructor\n"
                'BIO,141,D01,LEC,8W1,4,20,25,"Smith, John"\n',
                encoding="utf-8"
            )

            schedule = Schedule()
            self.assertTrue(schedule.load_csv(path))

            item = schedule.get_section("BIO", "141", "D01")
            self.assertIsNotNone(item)
            self.assertEqual(item.units, 4)
            self.assertEqual(item.tot_enrl, 20)
            self.assertEqual(item.cap_enrl, 25)

    def test_invalid_csv_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.csv"
            path.write_text("Subject,Catalog\nBIO,141\n")

            schedule = Schedule()
            self.assertFalse(schedule.load_csv(path))

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "missing.csv"
            self.assertFalse(Schedule().load_csv(path))

    def test_full_csv(self):
        schedule = Schedule()
        self.assertTrue(schedule.load_csv("courses.csv"))

        item = schedule.get_section("BIO", "141", "D01")
        self.assertIsNotNone(item)
        self.assertEqual(item.instructor, "Abrahams,Shaheem")
        self.assertEqual(item.units, 4)
        self.assertEqual(item.tot_enrl, 19)

        item2 = schedule.get_section("BIO", "142", "D01L")
        self.assertIsNotNone(item2)
        self.assertEqual(item2.component, "LAB")
        self.assertEqual(item2.units, 0)

        item3 = schedule.get_section("BIO", "142", "D02")
        self.assertIsNotNone(item3)
        self.assertEqual(item3.tot_enrl, 21)
if __name__ == "__main__":
    unittest.main()