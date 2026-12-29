
import unittest

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        if participant_id == "P001":
            return {
                "participant_id": participant_id,
                "status": "Enrolled"
            }

        if participant_id == "P002":
            return {
                "participant_id": participant_id,
                "status": "Registered"
            }

        return None


class TestV1Concolic(unittest.TestCase):

    def test_concolic_paths(self):

        # Initial concrete inputs
        seed = {
            "participant_id": "P001",
            "schedule_days": [0, 7, 28],
            "start_date": "2027-01-01",
            "window_days": 3
        }

        # Execute the initial successful path
        manager = VisitManager(FakeParticipantManager())

        visits = manager.schedule_visits(**seed)

        self.assertEqual(len(visits), 3)

        # Negate selected path constraints
        mutations = [
            (
                "Participant does not exist",
                {"participant_id": "P999"}
            ),
            (
                "Participant must be enrolled",
                {"participant_id": "P002"}
            ),
            (
                "Schedule must contain 1 to 12 visits",
                {"schedule_days": []}
            ),
            (
                "Schedule must contain 1 to 12 visits",
                {"schedule_days": list(range(13))}
            ),
            (
                "Visit days cannot be negative",
                {"schedule_days": [-1, 7, 28]}
            ),
            (
                "Visit days must be in increasing order",
                {"schedule_days": [0, 28, 7]}
            ),
            (
                "Window days must be between 0 and 14",
                {"window_days": -1}
            ),
            (
                "Window days must be between 0 and 14",
                {"window_days": 15}
            ),
            (
                "Invalid start date",
                {"start_date": "2027-02-30"}
            )
        ]

        for expected_error, changes in mutations:

            # Preserve the original valid inputs
            inputs = seed.copy()

            # Change one input to explore another path
            inputs.update(changes)

            manager = VisitManager(
                FakeParticipantManager()
            )

            with self.subTest(changes=changes):

                with self.assertRaisesRegex(
                    ValueError, expected_error
                ):
                    manager.schedule_visits(**inputs)

                self.assertEqual(len(manager.visits), 0)


if __name__ == "__main__":
    unittest.main()
