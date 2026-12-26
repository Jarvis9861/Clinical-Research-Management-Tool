# Participants module - Shiv Odedra (so259)
from operator import add

from datetime import date

PARTICIPANT_STATUSES = ["Registered", "Enrolled", "Withdrawn", "Completed"]


class ParticipantManager:
    def __init__(self, study_manager):
        self.study_manager = study_manager
        self.participants = []

    # returns tje participant with the given id or None if not found
    def find_participant(self, participant_id):
        for participant in self.participants:
            if participant["participant_id"] == participant_id:
                return participant
        return None

    # The User Stories:
    # P1: Register a new participant and return their id.
    def register_participant(self, name, date_of_birth, sex, conditions,
                             today):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name of participant is required")
        name =name.strip()
        if len(name) >= 60 or any(character.isdigit() for character in name):
            raise ValueError("name cant be longer than 60 characters and must have no digits")

        try:
            birth = date.fromisoformat(date_of_birth)
            current = date.fromisoformat(today)
        except (TypeError, ValueError) as error:
            raise ValueError("dates must be valid in the format YYYY-MM-DD") from error
        if birth.isoformat() != date_of_birth or current.isoformat() != today:
            raise ValueError(" dates must use YYYY-MM-DD")
        if birth > current:
            raise ValueError(" birth date must be before current date")
        age = current.year - birth.year
        if (current.month, current.day) < (birth.month, birth.day):
            age -= 1

        if age > 120:
            raise ValueError("Age cannot exceed 120 years")

        if sex not in ("M", "F"):
            raise ValueError("Sex must be M or F")

        if not isinstance(conditions, list) or not all(
                isinstance(item, str) and item.strip() for item in conditions
        ):
            raise ValueError("Provide a list of conditions or an empty list")

        highest_id = 0
        for participant in self.participants:
            if (
                    participant["name"].strip().casefold() == name.casefold()
                    and participant["date_of_birth"] == date_of_birth
            ):
                raise ValueError("A participant with this name and date of birth exists")

            existing_id = int(participant["participant_id"][1:])
            highest_id = max(highest_id, existing_id)

        participant_id = f"P{highest_id + 1:03d}"
        self.participants.append({
            "participant_id": participant_id,
            "name": name,
            "date_of_birth": date_of_birth,
            "sex": sex,
            "conditions": [item.strip() for item in conditions],
            "status": "Registered",
        })
        return participant_id

    # P2: Check if a participant meets a study's eligibility criteria.
    def check_eligibility(self, participant_id, study_id, today):
        pass

    # P3: Record a participant's consent for a study.
    def record_consent(self, participant_id, study_id, version,
                       consent_date, witness_name, today):
        pass

    # P4: Enrol a participant in a study at a site.
    def enrol_participant(self, participant_id, study_id, site_name, today):
        pass

    # P5: Randomise a participant to one of the study's arms.
    def randomise_participant(self, participant_id):
        pass

    # P6: Withdraw a participant with a reason.
    def withdraw_participant(self, participant_id, reason, withdrawal_date,
                             keep_data, today):
        pass

    # P7: Re-consent a participant to a new consent version.
    def reconsent_participant(self, participant_id, new_version,
                              consent_date, today):
        pass

    # P8: Generate a code for a participant.
    def generate_participant_code(self, participant_id, today):
        pass

    # P9: Search participants by study, status or age.
    def search_participants(self, study_id, status, min_age, max_age,
                            today):
        pass
