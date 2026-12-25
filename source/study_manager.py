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
            "status": "Planning"
        }
        self.studies.append(study)
        return study_id

    # S2: change the status of a study
    def change_study_status(self, study_id, new_status):
        pass

    # S3: set the eligibility criteria of a study
    def set_eligibility_criteria(self, study_id, min_age, max_age, sex,
                                 excluded_conditions):
        pass

    # S4: add a treatment arm to a study
    def add_study_arm(self, study_id, arm_name, ratio):
        pass

    # S5: add a site to a study
    def add_site(self, study_id, site_name, capacity):
        pass

    # S6: assign a member of staff to a study with a role
    def assign_staff(self, study_id, staff_name, role):
        pass

    # S7: close a study
    def close_study(self, study_id, today):
        pass

    # S8: search studies by phase, status or keyword
    def search_studies(self, phase, status, keyword):
        pass

    # S9: return a summary report of a study
    def study_summary_report(self, study_id, today):
        pass
