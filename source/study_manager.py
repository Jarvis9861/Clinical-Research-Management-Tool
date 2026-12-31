# Studies module - Gori Kadejoh (gk249)

from datetime import datetime

STUDY_STATUSES = ["Planning", "Recruiting", "Active", "Closed", "Archived"]
STAFF_ROLES = ["PI", "Coordinator", "Nurse", "Pharmacist"]


class StudyManager:
    def __init__(self):
        self.studies = []

    # returns the study with the given id or None if it doesnt exist
    def find_study(self, study_id):
        for study in self.studies:
            if study["study_id"] == study_id:
                return study
        return None

    # The User Stories:
    # S1: create a new study and return its id
    def create_study(self, title, phase, start_date, end_date,
                     target_enrolment):
        if title == "":
            raise Exception("Title cannot be empty")
        if len(title) >= 100:
            raise Exception("Title must be under 100 characters")
        for study in self.studies:
            if study["title"].lower() == title.lower():
                raise Exception("A study with this title already exists")
        if phase < 1 or phase > 4:
            raise Exception("Phase must be 1, 2, 3 or 4")
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d")
            end = datetime.strptime(end_date, "%Y-%m-%d")
        except ValueError:
            raise Exception("Dates must be in the format YYYY-MM-DD")
        if end <= start:
            raise Exception("End date must be after the start date")
        if target_enrolment < 1 or target_enrolment > 1000:
            raise Exception("Target must be between 1 and 1000")

        study_id = "S" + str(len(self.studies) + 1).zfill(3)
        study = {
            "study_id": study_id,
            "title": title,
            "phase": phase,
            "start_date": start_date,
            "end_date": end_date,
            "target_enrolment": target_enrolment,
            "consent_version": "1.0",
            "status": "Planning"
        }
        self.studies.append(study)
        return study_id

    # addition for p7(adding consent form)
    def update_consent_form(self, study_id, new_version, today):
        study = self.find_study(study_id)
        if study is None:
            raise ValueError("Study not found")
        if study["status"] in ("Closed", "Archived"):
            raise ValueError("Study is closed or archived")
        if not isinstance(new_version, str) or not new_version.strip():
            raise ValueError("Version is required")
        version = new_version.strip()
        previous = study.get("consent_version", "1.0")
        retired = study.get("retired_consent_versions", [])
        if version == previous or version in retired:
            raise ValueError("Version has already been used")
        published = datetime.strptime(today, "%Y-%m-%d").date()
        if published.isoformat() != today:
            raise ValueError("Date must use YYYY-MM-DD")
        if study.get("consent_updated_on", today) > today:
            raise ValueError("Update precedes the previous form update")
        study.update(consent_version=version, consent_updated_on=today,
                     retired_consent_versions=[*retired, previous])

    # S2: change the status of a study
    def change_study_status(self, study_id, new_status, enrolled_count):
        study = self.find_study(study_id)
        if study is None:
            raise Exception("Study not found")
        if new_status not in STUDY_STATUSES:
            raise Exception("That status does not exist")
        if study["status"] == "Archived":
            raise Exception("An archived study cannot be changed")
        if new_status == study["status"]:
            raise Exception("The study already has this status")
        current = STUDY_STATUSES.index(study["status"])
        if STUDY_STATUSES.index(new_status) != current + 1:
            raise Exception("A study can only move forward one stage")
        if new_status == "Recruiting":
            if "criteria" not in study:
                raise Exception("Eligibility criteria must be set first")
            if "arms" not in study or len(study["arms"]) == 0:
                raise Exception("The study needs at least one arm")
            if "sites" not in study or len(study["sites"]) == 0:
                raise Exception("The study needs at least one site")
        if new_status == "Active" and enrolled_count < 1:
            raise Exception("At least one participant must be enrolled")

        study["status"] = new_status

    # S3: set the eligibility criteria of a study
    def set_eligibility_criteria(self, study_id, min_age, max_age, sex,
                                 excluded_conditions):
        study = self.find_study(study_id)
        if study is None:
            raise Exception("Study not found")
        if study["status"] != "Planning":
            raise Exception("Criteria can only be set in Planning")
        if min_age < 0 or min_age > 120:
            raise Exception("Minimum age must be between 0 and 120")
        if max_age < 0 or max_age > 120:
            raise Exception("Maximum age must be between 0 and 120")
        if min_age > max_age:
            raise Exception("Minimum age cannot be higher than maximum age")
        if sex not in ["Any", "M", "F"]:
            raise Exception("Sex must be Any, M or F")
        if len(excluded_conditions) > 10:
            raise Exception("Only up to 10 excluded conditions allowed")
        for condition in excluded_conditions:
            if condition == "":
                raise Exception("Excluded conditions cannot be blank")

        study["criteria"] = {
            "min_age": min_age,
            "max_age": max_age,
            "sex": sex,
            "excluded_conditions": excluded_conditions
        }

    # S4: add a treatment arm to a study
    def add_study_arm(self, study_id, arm_name, ratio):
        study = self.find_study(study_id)
        if study is None:
            raise Exception("Study not found")
        if study["status"] != "Planning":
            raise Exception("Arms can only be added in Planning")
        if "arms" not in study:
            study["arms"] = []
        if arm_name == "":
            raise Exception("Arm name cannot be empty")
        if len(arm_name) > 30:
            raise Exception("Arm name must be 30 characters or less")
        for arm in study["arms"]:
            if arm["name"].lower() == arm_name.lower():
                raise Exception("An arm with this name already exists")
        if ratio < 1 or ratio > 5:
            raise Exception("Ratio must be between 1 and 5")
        if len(study["arms"]) >= 4:
            raise Exception("A study can have at most 4 arms")
        if "placebo" in arm_name.lower() and ratio != 1:
            raise Exception("A placebo arm must have a ratio of 1")

        study["arms"].append({"name": arm_name, "ratio": ratio})

    # S5: add a site to a study
    def add_site(self, study_id, site_name, capacity):
        study = self.find_study(study_id)
        if study is None:
            raise Exception("Study not found")
        if study["status"] in ["Closed", "Archived"]:
            raise Exception("Sites cannot be added to a closed study")
        if "sites" not in study:
            study["sites"] = []
        if site_name == "":
            raise Exception("Site name cannot be empty")
        for site in study["sites"]:
            if site["name"].lower() == site_name.lower():
                raise Exception("A site with this name already exists")
        if len(study["sites"]) >= 10:
            raise Exception("A study can have at most 10 sites")
        if capacity < 1 or capacity > study["target_enrolment"]:
            raise Exception("Capacity must be between 1 and the target")
        total = capacity
        for site in study["sites"]:
            total = total + site["capacity"]
        if total > study["target_enrolment"] * 2:
            raise Exception("Total capacity cannot be more than twice "
                            "the target")

        study["sites"].append({"name": site_name, "capacity": capacity})

    # S6: assign a member of staff to a study with a role
    def assign_staff(self, study_id, staff_name, role):
        study = self.find_study(study_id)
        if study is None:
            raise Exception("Study not found")
        if study["status"] in ["Closed", "Archived"]:
            raise Exception("Staff cannot be added to a closed study")
        if role not in STAFF_ROLES:
            raise Exception("Role must be PI, Coordinator, Nurse or "
                            "Pharmacist")
        if staff_name == "":
            raise Exception("Staff name cannot be empty")
        if "staff" not in study:
            study["staff"] = []

        pi_count = 0
        coordinator_count = 0
        nurse_count = 0
        for member in study["staff"]:
            if member["name"].lower() == staff_name.lower():
                raise Exception("This person already has a role")
            if member["role"] == "PI":
                pi_count = pi_count + 1
            elif member["role"] == "Coordinator":
                coordinator_count = coordinator_count + 1
            elif member["role"] == "Nurse":
                nurse_count = nurse_count + 1

        if role == "PI" and pi_count >= 1:
            raise Exception("The study already has a PI")
        if role == "Coordinator" and coordinator_count >= 2:
            raise Exception("The study already has 2 coordinators")
        if role == "Nurse" and nurse_count >= 5:
            raise Exception("The study already has 5 nurses")
        if role == "Pharmacist" and pi_count == 0:
            raise Exception("A PI must be added before a pharmacist")

        study["staff"].append({"name": staff_name, "role": role})

    # S7: closes the study, but only if nothing is still going on in it
    def close_study(self, study_id, today, participant_count, enrolled_count,
                    scheduled_visits, open_events, open_queries):
        study = self.find_study(study_id)
        if study is None:
            raise Exception("Study not found")
        if study["status"] != "Active":
            raise Exception("Only an active study can be closed")
        if participant_count < 1:
            raise Exception("A study with no participants cannot be closed")
        try:
            close_date = datetime.strptime(today, "%Y-%m-%d")
        except ValueError:
            raise Exception("Date must be in the format YYYY-MM-DD")
        start = datetime.strptime(study["start_date"], "%Y-%m-%d")
        if close_date < start:
            raise Exception("Closing date cannot be before the start date")

        # cant close if anything is still going on (people, visits, events
        # or queries)
        if enrolled_count > 0:
            raise Exception("There are still participants enrolled")
        if scheduled_visits > 0:
            raise Exception("There are still visits scheduled")
        if open_events > 0:
            raise Exception("There are still open adverse events")
        if open_queries > 0:
            raise Exception("There are still open data queries")

        study["status"] = "Closed"
        study["closed_date"] = today

    # S8: search studies by phase, status or keyword
    def search_studies(self, phase, status, keyword):
        if phase is not None and (phase < 1 or phase > 4):
            raise Exception("Phase must be 1, 2, 3 or 4")
        if status is not None and status not in STUDY_STATUSES:
            raise Exception("That status does not exist")
        if keyword is not None:
            if keyword == "":
                raise Exception("Keyword cannot be empty")
            if len(keyword) > 50:
                raise Exception("Keyword must be 50 characters or less")

        # studies are stored in the order they were made, which is the
        # same as the order of their ids
        results = []
        for study in self.studies:
            if phase is not None and study["phase"] != phase:
                continue
            if status is not None and study["status"] != status:
                continue
            if keyword is not None:
                if keyword.lower() not in study["title"].lower():
                    continue
            results.append(study)
        return results

    # S9: puts together a quick summary of how the study is going
    def study_summary_report(self, study_id, today, enrolled, withdrawn,
                             completed, adverse_events, serious_events):
        study = self.find_study(study_id)
        if study is None:
            raise Exception("Study not found")
        try:
            report_date = datetime.strptime(today, "%Y-%m-%d")
        except ValueError:
            raise Exception("Date must be in the format YYYY-MM-DD")
        start = datetime.strptime(study["start_date"], "%Y-%m-%d")
        if report_date < start:
            raise Exception("Report date cannot be before the start date")
        if enrolled < 0 or withdrawn < 0 or completed < 0:
            raise Exception("Participant counts cannot be negative")
        if adverse_events < 0 or serious_events < 0:
            raise Exception("Adverse event counts cannot be negative")
        if serious_events > adverse_events:
            raise Exception("Serious events cannot be more than all events")

        # everyone who joined counts towards recruitment, even if they
        # left or finished later on
        recruited = enrolled + withdrawn + completed
        percent = round(recruited * 100 / study["target_enrolment"], 1)
        if percent >= 100:
            label = "Target met"
        elif percent >= 75:
            label = "On track"
        elif percent >= 25:
            label = "Behind"
        else:
            label = "At risk"

        return {
            "title": study["title"],
            "status": study["status"],
            "enrolled": enrolled,
            "withdrawn": withdrawn,
            "completed": completed,
            "adverse_events": adverse_events,
            "serious_events": serious_events,
            "recruitment_percent": percent,
            "recruitment_label": label
        }
