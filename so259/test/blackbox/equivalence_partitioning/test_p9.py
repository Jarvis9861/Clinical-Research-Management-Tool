from copy import deepcopy
from so259.test.p9_fixture import SearchFixture

class SearchPartitions(SearchFixture):
    def test_all_and_numeric_id_order(self):
        before = deepcopy(self.people.participants)
        self.assertEqual(self.search(), ["P002", "P003", "P999", "P1000"])
        self.assertEqual(self.people.participants, before)

    def test_study_only(self):
        self.assertEqual(self.search(study="S001"), ["P999", "P1000"])

    def test_supported_statuses(self):
        for status, ids in [("Enrolled", ["P003", "P1000"]), ("Registered", ["P002"]),
                            ("Withdrawn", ["P999"]), ("Completed", [])]:
            with self.subTest(status=status):
                self.assertEqual(self.search(status=status), ids)

    def test_minimum_only(self):
        self.assertEqual(self.search(low=31), ["P999"])

    def test_maximum_only(self):
        self.assertEqual(self.search(high=29), ["P002"])

    def test_combined(self):
        self.assertEqual(self.search("S001", "Enrolled", 18, 65), ["P1000"])

    def test_unknown_study(self):
        self.assertEqual(self.search(study="S888"), [])

    def test_invalid_status(self):
        with self.assertRaisesRegex(ValueError, "Unknown participant status"):
            self.search(status="Active")

    def test_invalid_age_types(self):
        for value in ("abc", 1.5, True):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "whole numbers"):
                    self.search(low=value)

    def test_empty_records(self):
        self.people.participants.clear()
        self.assertEqual(self.search(), [])
