# Visits module - Michaela Ihekwoaba (mi243)

VISIT_STATUSES = ["Scheduled", "Completed", "Missed", "Cancelled"]


class VisitManager:
    def __init__(self, participant_manager):
        self.participant_manager = participant_manager
        self.visits = []
        self.queries = []

    # returns the visit with the given id or None if the visit doesnt exist
    def find_visit(self, visit_id):
        for visit in self.visits:
            if visit["visit_id"] == visit_id:
                return visit
        return None

    # returns the data query with the given id or None if not found
    def find_query(self, query_id):
        for query in self.queries:
            if query["query_id"] == query_id:
                return query
        return None

    # The User Stories:
    # V1: Create a participant's visit schedule.
    def schedule_visits(self, participant_id, schedule_days, start_date,
                        window_days):
        pass

    # V2: Check if a date is inside a visit's window.
    def check_visit_window(self, visit_id, actual_date):
        pass

    # V3: Record that a visit happened.
    def record_visit(self, visit_id, actual_date, today):
        pass

    # V4: Record the vital signs taken at a visit.
    def record_vitals(self, visit_id, systolic, diastolic, heart_rate,
                      temperature, weight):
        pass

    # V5: Triage the vital signs of a visit.
    def triage_vitals(self, visit_id):
        pass

    # V6: Mark a participant's overdue visits as missed.
    def mark_missed_visits(self, participant_id, today):
        pass

    # V7: Raise a data query on a visit.
    def raise_data_query(self, visit_id, field_name, message, raised_by):
        pass

    # V8: Resolve a data query.
    def resolve_data_query(self, query_id, resolution, resolved_by,
                           new_value):
        pass

    # V9: Calculate a participant's visit compliance.
    def calculate_compliance(self, participant_id, today):
        pass
