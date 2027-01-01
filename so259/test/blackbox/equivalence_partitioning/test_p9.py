from copy import deepcopy
from so259.test.p9_fixture import SearchFixture

class SearchPartitions(SearchFixture):
    #no filters returns every ID in numeric order. running the search should also leave stored records unchanged
    def test_all_and_numeric_id_order(self):
        before = deepcopy(self.people.participants)
        self.assertEqual(self.search(), ["P002", "P003", "P999", "P1000"])
        self.assertEqual(self.people.participants, before)
    #a study only search returns just the participants is S001
    def test_study_only(self):
        self.assertEqual(self.search(study="S001"), ["P999", "P1000"])
    #each valid status returns its own matching IDs
    def test_supported_statuses(self):
        for status, ids in [("Enrolled", ["P003", "P1000"]), ("Registered", ["P002"]),
                            ("Withdrawn", ["P999"]), ("Completed", [])]:
            with self.subTest(status=status):
                self.assertEqual(self.search(status=status), ids)
    #a minimum only search returns people aged 31 or older
    def test_minimum_only(self):
        self.assertEqual(self.search(low=31), ["P999"])
    #a maximum only search returns people aged 29 or younger
    def test_maximum_only(self):
        self.assertEqual(self.search(high=29), ["P002"])
    # only P1000 matches the study, enrolled status and age range
    def test_combined(self):
        self.assertEqual(self.search("S001", "Enrolled", 18, 65), ["P1000"])
    #searching for an unknown study returns a empty list
    def test_unknown_study(self):
        self.assertEqual(self.search(study="S888"), [])
    #active is a unsuported participant status so will rasie an error
    def test_invalid_status(self):
        with self.assertRaisesRegex(ValueError, "Unknown participant status"):
            self.search(status="Active")
    #text or decimal or boolean values are all invalid age filters
    def test_invalid_age_types(self):
        for value in ("abc", 1.5, True):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "whole numbers"):
                    self.search(low=value)
    #searching a empty participant list returns no matches.
    def test_empty_records(self):
        self.people.participants.clear()
        self.assertEqual(self.search(), [])
