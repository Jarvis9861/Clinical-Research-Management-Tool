# Safety module - Haries Sathyamurthy (hs621)


class SafetyManager:
    def __init__(self, participant_manager):
        self.participant_manager = participant_manager
        self.adverse_events = []
        self.dispensing = []
        self.action_log = []

    # returns the adverse event with the given id or None if not found
    def find_adverse_event(self, event_id):
        for event in self.adverse_events:
            if event["event_id"] == event_id:
                return event
        return None

    # The User Stories:
    # A1: Report an adverse event for a participant.
    def report_adverse_event(self, participant_id, description, grade,
                             serious, onset_date, today):
        pass

    # A2: Get the reporting deadline of an adverse event.
    def get_reporting_deadline(self, event_id):
        pass

    # A3: Assess how likely it is that the study drug caused an event.
    def assess_causality(self, event_id, days_since_dose, stopped_on_removal,
                         returned_on_restart, other_cause):
        pass

    # A4: Record study drug given to a participant.
    def record_dispensing(self, participant_id, drug_code, quantity, today):
        pass

    # A5: Calculate the new dose after an adverse event.
    def calculate_dose_change(self, current_dose, grade, related,
                              previous_reductions):
        pass

    # A6: Check a study's stopping rules.
    def check_stopping_rules(self, study_id):
        pass

    # A7: Update the outcome of an adverse event.
    def update_adverse_event_outcome(self, event_id, outcome, outcome_date,
                                     today):
        pass

    # A8: Log an action done by a user.
    def log_action(self, user_name, role, action, record_id, today):
        pass

    # A9: Export a study's safety report to a text file.
    def export_safety_report(self, study_id, file_name, today):
        pass
