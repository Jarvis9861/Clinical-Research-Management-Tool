import sys

from datetime import date
from source.data_file import load_data, save_data
from source.participant_manager import ParticipantManager
from source.safety_manager import SafetyManager
from source.study_manager import StudyManager
from source.visit_manager import VisitManager

DATA_FILE = "clinical_data.json"


# passes a prompt to the user and returns the number they enter
def input_number(message):
    print(message)
    try:
        return int(input())
    except ValueError:
        print("Error reading in integer value")
        return -1


# passes a prompt to the user and returns the text they enter
def input_text(message):
    print(message)
    return input().strip()


# Modules:
# Studies menu - Gori Kadejoh
def studies_menu():
    print("\n--- Studies ---")
    print("1. Create study")
    print("2. Set eligibility criteria")
    print("3. Add study arm")
    print("4. Add site")
    print("5. Change study status")
    print ("10. Update Consent Form")
    print("6. Assign staff")
    print("7. Search studies")
    print("8. Close study")
    print("9. Study summary report")
    print("0. Back\n")
    user_input = input_number("Please choose an option.")
    if user_input == 1:
        create_study_menu()
    elif user_input == 2:
        set_criteria_menu()
    elif user_input == 3:
        add_arm_menu()
    elif user_input == 10:
        study_id = input_text("Enter the study ID:")
        version = input_text("Enter the new consent form version:")
        try:
            study_manager.update_consent_form(study_id, version, date.today().isoformat())
            print("Consent form updated")
        except ValueError as error:
            print(error)
        studies_menu()
    elif user_input == 4:
        add_site_menu()
    elif user_input == 5:
        change_status_menu()
    elif user_input == 6:
        assign_staff_menu()
    elif user_input == 7:
        search_studies_menu()
    elif user_input == 8:
        close_study_menu()
    elif user_input == 9:
        summary_report_menu()
    elif user_input == 0:
        main_menu()
    else:
        print("Please enter a valid option")
        studies_menu()


# asks for the study details and creates the study
def create_study_menu():
    title = input_text("Enter the study title:")
    phase = input_number("Enter the phase (1-4):")
    start_date = input_text("Enter the start date (YYYY-MM-DD):")
    end_date = input_text("Enter the end date (YYYY-MM-DD):")
    target = input_number("Enter the target number of participants:")
    try:
        study_id = study_manager.create_study(title, phase, start_date,
                                              end_date, target)
        print(f"Study {study_id} created")
    except Exception as error:
        print(error)
    studies_menu()


# asks for the eligibility criteria and saves them to the study
def set_criteria_menu():
    study_id = input_text("Enter the study ID (e.g. S001):")
    min_age = input_number("Enter the minimum age:")
    max_age = input_number("Enter the maximum age:")
    sex = input_text("Enter the sex (Any, M or F):")
    conditions_text = input_text("Enter excluded conditions, separated "
                                 "by commas (leave blank for none):")
    conditions = []
    if conditions_text != "":
        for condition in conditions_text.split(","):
            conditions.append(condition.strip())
    try:
        study_manager.set_eligibility_criteria(study_id, min_age, max_age,
                                               sex, conditions)
        print("Eligibility criteria saved")
    except Exception as error:
        print(error)
    studies_menu()


# asks for the arm details and adds the arm to the study
def add_arm_menu():
    study_id = input_text("Enter the study ID (e.g. S001):")
    arm_name = input_text("Enter the arm name:")
    ratio = input_number("Enter the allocation ratio (1-5):")
    try:
        study_manager.add_study_arm(study_id, arm_name, ratio)
        print(f"Arm {arm_name} added")
    except Exception as error:
        print(error)
    studies_menu()


# asks for the site details and adds the site to the study
def add_site_menu():
    study_id = input_text("Enter the study ID (e.g. S001):")
    site_name = input_text("Enter the site name:")
    capacity = input_number("Enter the site capacity:")
    try:
        study_manager.add_site(study_id, site_name, capacity)
        print(f"Site {site_name} added")
    except Exception as error:
        print(error)
    studies_menu()


# asks for the new status and changes the status of the study
def change_status_menu():
    study_id = input_text("Enter the study ID (e.g. S001):")
    new_status = input_text("Enter the new status (Planning, Recruiting, "
                            "Active, Closed or Archived):")
    enrolled_count = 0
    for participant in participant_manager.participants:
        if "study_id" in participant:
            if participant["study_id"] == study_id:
                if participant["status"] == "Enrolled":
                    enrolled_count = enrolled_count + 1
    try:
        study_manager.change_study_status(study_id, new_status,
                                          enrolled_count)
        print(f"Study {study_id} is now {new_status}")
    except Exception as error:
        print(error)
    studies_menu()


# asks for the staff details and assigns them to the study
def assign_staff_menu():
    study_id = input_text("Enter the study ID (e.g. S001):")
    staff_name = input_text("Enter the staff member's name:")
    role = input_text("Enter the role (PI, Coordinator, Nurse or "
                      "Pharmacist):")
    try:
        study_manager.assign_staff(study_id, staff_name, role)
        print(f"{staff_name} added as {role}")
    except Exception as error:
        print(error)
    studies_menu()


# asks for the filters and prints the studies that match
def search_studies_menu():
    phase_text = input_text("Enter a phase (1-4), or leave blank for any:")
    status = input_text("Enter a status, or leave blank for any:")
    keyword = input_text("Enter a keyword, or leave blank for any:")
    phase = None
    if phase_text != "":
        try:
            phase = int(phase_text)
        except ValueError:
            phase = -1
    if status == "":
        status = None
    if keyword == "":
        keyword = None
    try:
        results = study_manager.search_studies(phase, status, keyword)
        if len(results) == 0:
            print("No studies found")
        for study in results:
            print(f"{study['study_id']} - {study['title']} "
                  f"(phase {study['phase']}, {study['status']})")
    except Exception as error:
        print(error)
    studies_menu()


# counts up whats still going on in the study, then tries to close it
def close_study_menu():
    study_id = input_text("Enter the study ID (e.g. S001):")
    today = input_text("Enter the closing date (YYYY-MM-DD):")
    participant_count = 0
    enrolled_count = 0
    participant_ids = []
    for participant in participant_manager.participants:
        if "study_id" in participant:
            if participant["study_id"] == study_id:
                participant_count = participant_count + 1
                participant_ids.append(participant["participant_id"])
                if participant["status"] == "Enrolled":
                    enrolled_count = enrolled_count + 1

    scheduled_visits = 0
    visit_ids = []
    for visit in visit_manager.visits:
        if visit["participant_id"] in participant_ids:
            visit_ids.append(visit["visit_id"])
            if visit["status"] == "Scheduled":
                scheduled_visits = scheduled_visits + 1

    open_events = 0
    for event in safety_manager.adverse_events:
        if event["participant_id"] in participant_ids:
            if event["status"] == "Open":
                open_events = open_events + 1

    open_queries = 0
    for query in visit_manager.queries:
        if query["visit_id"] in visit_ids:
            if query["status"] == "Open":
                open_queries = open_queries + 1

    try:
        study_manager.close_study(study_id, today, participant_count,
                                  enrolled_count, scheduled_visits,
                                  open_events, open_queries)
        print(f"Study {study_id} is now closed")
    except Exception as error:
        print(error)
    studies_menu()


# counts up the participants and events for the study and prints the
# summary
def summary_report_menu():
    study_id = input_text("Enter the study ID (e.g. S001):")
    today = input_text("Enter today's date (YYYY-MM-DD):")
    enrolled = 0
    withdrawn = 0
    completed = 0
    participant_ids = []
    for participant in participant_manager.participants:
        if "study_id" in participant:
            if participant["study_id"] == study_id:
                participant_ids.append(participant["participant_id"])
                if participant["status"] == "Enrolled":
                    enrolled = enrolled + 1
                elif participant["status"] == "Withdrawn":
                    withdrawn = withdrawn + 1
                elif participant["status"] == "Completed":
                    completed = completed + 1

    adverse_events = 0
    serious_events = 0
    for event in safety_manager.adverse_events:
        if event["participant_id"] in participant_ids:
            adverse_events = adverse_events + 1
            if event["serious"]:
                serious_events = serious_events + 1

    try:
        report = study_manager.study_summary_report(
            study_id, today, enrolled, withdrawn, completed,
            adverse_events, serious_events)
        print(f"\n--- {report['title']} ({report['status']}) ---")
        print(f"Enrolled: {report['enrolled']}")
        print(f"Withdrawn: {report['withdrawn']}")
        print(f"Completed: {report['completed']}")
        print(f"Adverse events: {report['adverse_events']} "
              f"({report['serious_events']} serious)")
        print(f"Recruitment: {report['recruitment_percent']}% - "
              f"{report['recruitment_label']}")
    except Exception as error:
        print(error)
    studies_menu()


# Participants menu - Shiv Odedra
def participants_menu():
    while True:
        print("\n--- Participants ---")
        print("1. Register participant")
        print("2. Check Eligibility")
        print("3. Record Consent")
        print ("4. Enroll Participant")
        print ("5. Add Participant to a Study Arm")
        print ("6. Withdraw Participant")
        print ("7. Re-Consent Participant")
        print ("8. Generate Participant Code")
        print ("9. Search Participants")
        print("0. Back\n")
        choice = input_number("please select an option")
        if choice ==0:
            return main_menu()
        if choice == 2:
            participant_id = input_text("enter the id of the participant: ")
            study_id = input_text("enter the id of the study")
            result = participant_manager.check_eligibility(
                participant_id, study_id, date.today().isoformat())
            print(result)
            continue
        if choice ==3:
            participant_id = input_text("enter the id of the participant: ")
            study_id = input_text("enter the id of the study")
            version = input_text("enter the signed consent form version: ")
            consent_date = input_text("enter the signing date (YYYY-MM-DD): ")
            witness = input_text("enter the witnesses name: ")
            try:
                participant_manager.record_consent(participant_id, study_id, version, consent_date, witness, date.today().isoformat())
                print ("Consent record saved")
            except ValueError as error:
                print(error)
            continue
        if choice == 4:
            participant_id = input_text("Enter the participant ID:")
            study_id = input_text("Enter the study ID:")
            site_name = input_text("Enter the recruitment site name:")
            try:
                participant_manager.enrol_participant(
                    participant_id, study_id, site_name, date.today().isoformat()
                )
                print(f"Participant {participant_id} enrolled in {study_id}")
            except ValueError as error:
                print(error)
            continue
        if choice == 5:
            participant_id = input_text("Enter the participant ID:")
            try:
                arm_name = participant_manager.randomise_participant(participant_id)
                print(f"Participant {participant_id} allocated to {arm_name}")
            except ValueError as error:
                print(error)
            continue
        if choice == 6:
            participant_id = input_text("Enter the participant ID:")
            reason = input_text("Reason (adverse event, participant choice, lost to "
                                "follow-up, investigator decision or death):")
            withdrawn = input_text("Withdrawal date (YYYY-MM-DD):")
            answer = input_text("Keep participant data? (yes/no):").lower()
            if answer not in ("yes", "no"):
                print("Enter yes or no")
                continue
            try:
                count = participant_manager.withdraw_participant(
                    participant_id, reason, withdrawn, answer == "yes",
                    date.today().isoformat(), visits=visit_manager.visits,
                    adverse_events=safety_manager.adverse_events
                )
                print(f"Participant withdrawn. Visits cancelled: {count}")
            except ValueError as error:
                print(error)
            continue
        if choice == 7:
            participant_id = input_text("Enter the participant ID:")
            version = input_text("Enter the current consent form version:")
            signed = input_text("Enter the signing date (YYYY-MM-DD):")
            try:
                timing = participant_manager.reconsent_participant(
                    participant_id, version, signed, date.today().isoformat()
                )
                print(f"Re-consent recorded: {timing}")
            except ValueError as error:
                print(error)
            continue
        if choice == 8:
            participant_id = input_text("Enter the participant ID:")
            try:
                code = participant_manager.generate_participant_code(
                    participant_id, date.today().isoformat()
                )
                print(f"Participant code: {code}")
            except ValueError as error:
                print(error)
            continue
        if choice == 9:
            study_id = input_text("Study ID (blank for any):").upper() or None
            status = input_text("Status: Registered, Enrolled, Withdrawn or Completed "
                                "(blank for any):").capitalize() or None
            minimum = input_text("Minimum age (blank for any):")
            maximum = input_text("Maximum age (blank for any):")
            try:
                min_age = int(minimum) if minimum else None
                max_age = int(maximum) if maximum else None
            except ValueError:
                print("Age filters must be whole numbers from 0 to 120")
                continue
            try:
                matches = participant_manager.search_participants(
                    study_id, status, min_age, max_age, date.today().isoformat()
                )
                print(", ".join(matches) if matches else "No matching participants")
            except ValueError as error:
                print(error)
            continue

        if choice !=1:
            print("enter a valid option")
            continue
        name = input_text("enter participants name: ")
        birth = input_text("enter the date of birth in format (YYYY-MM-DD): ")
        sex = input_text(" enter the sex (M or F): ")
        answer = input_text("enter any conditions seperated by commas(,): ")
        conditions = answer.split(",") if answer else []
        try:
            participant_id = participant_manager.register_participant(name, birth, sex, conditions, date.today().isoformat())
            print(f"participant {participant_id} registered")
        except ValueError as error:
            print(error)


# Visits menu - Michaela Ihekwoaba
def visits_menu():
    print("\n--- Visits ---")
    print("0. Back\n")
    user_input = input_number("Please choose an option.")
    if user_input == 0:
        main_menu()
    else:
        print("Please enter a valid option")
        visits_menu()


# Safety menu - Haries Sathyamurthy
def safety_menu():
    print("\n--- Safety ---")
    print("0. Back\n")
    user_input = input_number("Please choose an option.")
    if user_input == 0:
        main_menu()
    else:
        print("Please enter a valid option")
        safety_menu()


# loads the saved data into the managers when the program starts
def load():
    data = load_data(DATA_FILE)
    if data is not None:
        study_manager.studies = data["studies"]
        participant_manager.participants = data["participants"]
        visit_manager.visits = data["visits"]
        visit_manager.queries = data["queries"]
        safety_manager.adverse_events = data["adverse_events"]
        safety_manager.dispensing = data["dispensing"]
        safety_manager.action_log = data["action_log"]


# saves the data from the managers before the program exits
def save():
    data = {
        "studies": study_manager.studies,
        "participants": participant_manager.participants,
        "visits": visit_manager.visits,
        "queries": visit_manager.queries,
        "adverse_events": safety_manager.adverse_events,
        "dispensing": safety_manager.dispensing,
        "action_log": safety_manager.action_log,
    }
    save_data(DATA_FILE, data)


# prints the main menu and handles user input for main menu commands
def main_menu():
    print("\n1. Studies")
    print("2. Participants")
    print("3. Visits")
    print("4. Safety")
    print("0. Save and exit\n")

    user_input = input_number("Please choose an option.")

    if user_input == 1:
        studies_menu()
    elif user_input == 2:
        participants_menu()
    elif user_input == 3:
        visits_menu()
    elif user_input == 4:
        safety_menu()
    elif user_input == 0:
        save()
        sys.exit(0)
    else:
        print("Please enter a number from 0 - 4")
        main_menu()


def main():
    print("Welcome to the Clinical Research Management Tool!\n")
    load()
    main_menu()


if __name__ == "__main__":
    study_manager = StudyManager()
    participant_manager = ParticipantManager(study_manager)
    visit_manager = VisitManager(participant_manager)
    safety_manager = SafetyManager(participant_manager)
    main()
