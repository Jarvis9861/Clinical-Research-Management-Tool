# Visits module - Michaela Ihekwoaba (mi243)

from datetime import date, timedelta

VISIT_STATUSES = ["Scheduled", "Completed", "Missed"]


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

        # Check that the participant exists
        participant = self.participant_manager.find_participant(
            participant_id
        )

        if participant is None:
            raise ValueError("Participant does not exist.")

        # Only enrolled participants can have visits
        if participant["status"] != "Enrolled":
            raise ValueError("Participant must be enrolled.")

        # Prevent duplicate schedules
        for visit in self.visits:
            if visit["participant_id"] == participant_id:
                raise ValueError("Participant already has a schedule.")

        # Validate the number of visits
        if not isinstance(schedule_days, list):
            raise ValueError("Schedule days must be a list.")

        if len(schedule_days) < 1 or len(schedule_days) > 12:
            raise ValueError("Schedule must contain 1 to 12 visits.")

        # Validate individual visit days
        for day in schedule_days:
            if type(day) is not int:
                raise ValueError("Visit days must be whole numbers.")

            if day < 0:
                raise ValueError("Visit days cannot be negative.")

        # Check that visit days are strictly increasing
        for i in range(1, len(schedule_days)):
            if schedule_days[i] <= schedule_days[i - 1]:
                raise ValueError(
                    "Visit days must be in increasing order."
                )

        # Validate the visit window
        if type(window_days) is not int:
            raise ValueError("Window days must be a whole number.")

        if window_days < 0 or window_days > 14:
            raise ValueError("Window days must be between 0 and 14.")

        # Validate the start date
        try:
            start = date.fromisoformat(start_date)
        except (ValueError, TypeError):
            raise ValueError("Invalid start date.")

        if start.isoformat() != start_date:
            raise ValueError("Use YYYY-MM-DD date format.")

        # Generate unique visit IDs
        next_id = max(
            (int(v["visit_id"][1:]) for v in self.visits),
            default=0
        ) + 1

        new_visits = []

        # Create each scheduled visit
        for index, day in enumerate(schedule_days, start=1):

            try:
                scheduled_date = start + timedelta(days=day)
                window_start = scheduled_date - timedelta(days=window_days)
                window_end = scheduled_date + timedelta(days=window_days)
            except OverflowError:
                raise ValueError("Visit date is outside the supported range.")

            visit = {
                "visit_id": f"V{next_id:03d}",
                "participant_id": participant_id,
                "visit_number": index,
                "scheduled_date": scheduled_date.isoformat(),
                "window_days": window_days,
                "window_start": window_start.isoformat(),
                "window_end": window_end.isoformat(),
                "actual_date": None,
                "status": "Scheduled",
                "locked": False,
                "protocol_deviation": False,
                "vitals": None,
                "triage": None
            }

            new_visits.append(visit)
            next_id += 1

        # Save the schedule in the visit manager
        self.visits.extend(new_visits)

        return new_visits



    # V2: Check if a date is inside a visit's window.
    def check_visit_window(self, visit_id, actual_date):

        # Check that the visit exists
        visit = self.find_visit(visit_id)

        if visit is None:
            raise ValueError("Visit does not exist.")

        # Only scheduled visits can be checked
        if visit["status"] != "Scheduled":
            raise ValueError(
                "Only scheduled visits can be checked."
            )

        # Validate the actual visit date
        try:
            actual = date.fromisoformat(actual_date)
        except (ValueError, TypeError):
            raise ValueError("Invalid actual date.")

        if actual.isoformat() != actual_date:
            raise ValueError("Use YYYY-MM-DD date format.")

        # Retrieve the scheduled date and allowed window
        scheduled = date.fromisoformat(
            visit["scheduled_date"]
        )

        window_start = date.fromisoformat(
            visit["window_start"]
        )

        window_end = date.fromisoformat(
            visit["window_end"]
        )

        # Check whether the visit is outside the window
        if actual < window_start:
            return "Too early"

        if actual > window_end:
            return "Too late"

        # Check whether the visit is within the window
        if actual < scheduled:
            return "Early"

        if actual > scheduled:
            return "Late"

        return "On time"



    # V3: Record that a visit happened.
    def record_visit(self, visit_id, actual_date, today):

        # Check that the visit exists
        visit = self.find_visit(visit_id)

        if visit is None:
            raise ValueError("Visit does not exist.")

        # Only scheduled visits can be recorded
        if visit["status"] != "Scheduled":
            raise ValueError("Only scheduled visits can be recorded.")

        # Check whether the visit record is locked
        if visit["locked"]:
            raise ValueError("Visit record is locked.")

        # Find the participant
        participant = self.participant_manager.find_participant(
            visit["participant_id"]
        )

        if participant is None:
            raise ValueError("Participant does not exist.")

        # Reject withdrawn participants
        if participant["status"] == "Withdrawn":
            raise ValueError("Participant has withdrawn.")

        # Validate the dates
        try:
            actual = date.fromisoformat(actual_date)
            current = date.fromisoformat(today)
        except (ValueError, TypeError):
            raise ValueError("Invalid date.")

        if actual.isoformat() != actual_date or current.isoformat() != today:
            raise ValueError("Use YYYY-MM-DD date format.")

        # Check that the visit is not in the future
        if actual > current:
            raise ValueError("Visit date cannot be in the future.")

        # Check the participant's enrolment date
        enrolment_date = participant.get("enrolment_date")

        if enrolment_date is None:
            raise ValueError("Participant has no enrolment date.")

        enrolled = date.fromisoformat(enrolment_date)

        if actual < enrolled:
            raise ValueError("Visit date cannot be before enrolment.")

        # Check that previous visits are no longer scheduled
        for previous in self.visits:

            if (
                previous["participant_id"] == visit["participant_id"]
                and previous["visit_number"] < visit["visit_number"]
                and previous["status"] == "Scheduled"
            ):
                raise ValueError(
                    "Previous visits must be recorded or marked as missed."
                )

        # Use V2 to check the visit window
        window_result = self.check_visit_window(
            visit_id, actual_date
        )

        # Flag visits outside the allowed window
        visit["protocol_deviation"] = window_result in (
            "Too early", "Too late"
        )

        # Record the completed visit
        visit["actual_date"] = actual_date
        visit["status"] = "Completed"

        return visit



    # V4: Record the vital signs taken at a visit.
    def record_vitals(self, visit_id, systolic, diastolic, heart_rate,
                      temperature, weight):

        visit = self.find_visit(visit_id)

        if visit is None:
            raise ValueError("Visit does not exist.")

        if visit["status"] != "Completed":
            raise ValueError("Visit must be completed.")

        if visit["locked"]:
            raise ValueError("Visit record is locked.")

        # Define acceptable ranges
        ranges = [
            ("Systolic", systolic, 50, 250),
            ("Diastolic", diastolic, 30, 150),
            ("Heart rate", heart_rate, 30, 220),
            ("Temperature", temperature, 34, 42),
            ("Weight", weight, 20, 300)
        ]

        # Validate all five values
        for name, value, minimum, maximum in ranges:

            if type(value) not in (int, float):
                raise ValueError(f"{name} must be a number.")

            if not minimum <= value <= maximum:
                raise ValueError(
                    f"{name} must be between "
                    f"{minimum} and {maximum}."
                )

        # Validate blood pressure
        if systolic <= diastolic:
            raise ValueError(
                "Systolic must be higher than diastolic."
            )

        # Save only when all values are valid
        visit["vitals"] = {
            "systolic": systolic,
            "diastolic": diastolic,
            "heart_rate": heart_rate,
            "temperature": temperature,
            "weight": weight
        }

        visit["triage"] = None

        return visit["vitals"]



    # V5: Triage the vital signs of a visit.
    def triage_vitals(self, visit_id):

        # Check that the visit exists
        visit = self.find_visit(visit_id)

        if visit is None:
            raise ValueError("Visit does not exist.")

        # Check that vitals have been recorded
        vitals = visit["vitals"]

        if vitals is None:
            raise ValueError("Vital signs have not been recorded.")

        # Check that all five vitals are present
        required_fields = [
            "systolic",
            "diastolic",
            "heart_rate",
            "temperature",
            "weight"
        ]

        for field in required_fields:
            if field not in vitals or vitals[field] is None:
                raise ValueError("All five vital signs must be present.")

        systolic = vitals["systolic"]
        diastolic = vitals["diastolic"]
        heart_rate = vitals["heart_rate"]
        temperature = vitals["temperature"]

        # Critical alert
        if (
            systolic >= 180
            or diastolic >= 120
            or systolic <= 80
            or temperature >= 39.5
            or heart_rate >= 140
        ):
            level = "Critical"

        # High alert
        elif (
            systolic >= 140
            or diastolic >= 90
            or temperature >= 38
            or heart_rate > 100
        ):
            level = "High"

        # Moderate alert
        elif heart_rate < 50 or systolic <= 90:
            level = "Moderate"

        # Normal alert
        else:
            level = "Normal"

        # Store the alert level
        visit["triage"] = level

        return level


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
