# Studies module - Gori Kadejoh (gk249)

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
    # S1: Create a new study and return its id.
    def create_study(self, title, phase, start_date, end_date,
                     target_enrolment):
        pass

    # S2: Change the status of a study.
    def change_study_status(self, study_id, new_status):
        pass

    # S3: Set the eligibility criteria of a study.
    def set_eligibility_criteria(self, study_id, min_age, max_age, sex,
                                 excluded_conditions):
        pass

    # S4: Add a treatment arm to a study.
    def add_study_arm(self, study_id, arm_name, ratio):
        pass

    # S5: Add a site to a study.
    def add_site(self, study_id, site_name, capacity):
        pass

    # S6: Assign a member of staff to a study with a role.
    def assign_staff(self, study_id, staff_name, role):
        pass

    # S7: Close a study.
    def close_study(self, study_id, today):
        pass

    # S8: Search studies by phase, status or keyword.
    def search_studies(self, phase, status, keyword):
        pass

    # S9: Return a summary report of a study.
    def study_summary_report(self, study_id, today):
        pass
