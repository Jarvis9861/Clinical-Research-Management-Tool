# Participants module - Shiv Odedra (so259)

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
        pass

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
