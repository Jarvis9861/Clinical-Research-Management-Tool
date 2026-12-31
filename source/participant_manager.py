# Participants module - Shiv Odedra (so259)
from calendar import error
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
        participant = self.find_participant(participant_id)
        if participant is None:
            return ("Participant not found")
        study = self.study_manager.find_study(study_id)
        if study is None:
            return ("Study not found")
        if study ["status"] != "Recruiting":
            return ("Study is not recruiting")
        criteria = study.get("criteria")
        if not criteria:
            return "Eligibility criteria have not been set"
        if participant ["status"]=="Withdrawn":
            return "Participant has withdrawn"
        if participant ["status"]== "Enrolled":
            return "Participant is already enrolled"

        try:
            current = date.fromisoformat(today)
        except (TypeError, ValueError):
            return "screening date must be a valid date in format (YYYY-MM-DD)"
        if current.isoformat() !=today:
            return "screening date must be a valid date in format (YYYY-MM-DD)"
        birth = date.fromisoformat(participant["date_of_birth"])
        if birth > current:
            return "screening date preceeds birth date"
        age = current.year - birth.year
        if (current.month, current.day) < (birth.month, birth.day):
            age -= 1
        if not criteria["min_age"] <= age <= criteria["max_age"]:
            return "Age outside the eligible range"
        if criteria ["sex"] != "Any" and participant ["sex"] != criteria ["sex"]:
            return "Sex does not match study criteria"

        exclusions = {item.strip().casefold() for item in criteria["excluded_conditions"]}
        for condition in participant["conditions"]:
            if condition.strip().casefold() in exclusions:
                return f"Excluded condition: {condition.strip()}"
        return "Eligible"

    # P3: Record a participant's consent for a study.
    def record_consent(self, participant_id, study_id, version,
                       consent_date, witness_name, today):
        participant = self.find_participant(participant_id)
        if participant is None:
            raise ValueError("Participant not found")
        study = self.study_manager.find_study(study_id)
        if study is None:
            raise ValueError("Study not found")
        if participant ["status"] == "Withdrawn":
            raise ValueError("Participant has withdrawn")

        current_version = study.get("consent_version", "1.0")
        if not isinstance(version, str) or not version.strip():
            raise ValueError("Consent form version is required")
        if version.strip() != current_version:
            raise ValueError("Consent form version does not match this study")

        try:
            signed = date.fromisoformat(consent_date)
            current = date.fromisoformat(today)
        except (TypeError, ValueError) as error:
            raise ValueError("Dates musr use YYYY-MM-DD")
        days_since_signing = (current - signed).days
        if days_since_signing < 0 or days_since_signing > 30:
            raise ValueError("Consent form must be within the last 30 days")

        if not isinstance(witness_name, str) or not witness_name.strip():
            raise ValueError("Witness name is required")
        witness = "".join(witness_name.split())
        if witness.casefold() == "".join(participant["name"].split()).casefold():
            raise ValueError("Participant cannot witness their own consent")

        record = {
            "study_id": study_id,
            "version": current_version,
            "consent_date": consent_date,
            "witness_name": witness,
        }
        history = participant.setdefault("consents", [])
        if record not in history:
            history.append(record)
    # P4: Enrol a participant in a study at a site.
    def enrol_participant(self, participant_id, study_id, site_name, today):
        result = self.check_eligibility(participant_id, study_id, today)
        if result != "Eligible":
            raise ValueError(result)
        participant = self.find_participant(participant_id)
        study = self.study_manager.find_study(study_id)
        if participant.get("study_id"):
            raise ValueError("Participant already has an enrolment record")
        if today < study["start_date"]:
            raise ValueError("Study has not started")

        version = study.get("consent_version", "1.0")
        has_consent = any(
            consent["study_id"] == study_id
            and consent["version"] == version
            and consent["consent_date"] <= today
            for consent in participant.get("consents", [])
        )
        if not has_consent:
            raise ValueError("Current consent for this study is required")

        for site in study.get("sites", []):
            if site["name"].casefold() == site_name.strip().casefold():
                break
        else:
            raise ValueError("Site does not belong to this study")

        enrolments = [person for person in self.participants
                      if person.get("study_id") == study_id]
        if len(enrolments) >= study["target_enrolment"]:
            raise ValueError("Study recruitment target has been reached")
        site_count = sum(person["site_name"] == site["name"] for person in enrolments)
        if site_count >= site["capacity"]:
            raise ValueError("Site has reached capacity")

        participant.update({
            "status": "Enrolled",
            "study_id": study_id,
            "site_name": site["name"],
            "enrolment_date": today,
        })
        return study_id

    # P5: Randomise a participant to one of the study's arms.
    def randomise_participant(self, participant_id):
            participant = self.find_participant(participant_id)
            if participant is None:
                raise ValueError("Participant not found")
            if participant["status"] != "Enrolled":
                raise ValueError("Participant must be enrolled")
            if participant.get("arm_name"):
                raise ValueError("Participant already has an arm allocation")

            study_id = participant.get("study_id")
            study = self.study_manager.find_study(study_id)
            if study is None:
                raise ValueError("Participant's study not found")
            arms = study.get("arms", [])
            if not arms:
                raise ValueError("Study has no treatment arms")

            counts = {arm["name"]: 0 for arm in arms}
            for person in self.participants:
                name = person.get("arm_name")
                if person.get("study_id") == study_id and name in counts:
                    counts[name] += 1

            next_total = sum(counts.values()) + 1
            total_ratio = sum(arm["ratio"] for arm in arms)
            best_score = None
            for arm in arms:
                name = arm["name"]
                score = next_total * arm["ratio"] - counts[name] * total_ratio
                if best_score is None or score > best_score:
                    best_score = score
                    selected_name = name

            participant["arm_name"] = selected_name
            return selected_name

    # P6: Withdraw a participant with a reason.
    def withdraw_participant(self, participant_id, reason, withdrawal_date,
                             keep_data, today, *, visits, adverse_events):
        person = self.find_participant(participant_id)
        if person is None:
            raise ValueError("Participant not found")
        if person["status"] != "Enrolled":
            raise ValueError("Only enrolled participants can be withdrawn")
        reasons = ("adverse event", "participant choice", "lost to follow-up",
                   "investigator decision", "death")
        if not isinstance(reason, str) or reason.strip().lower() not in reasons:
            raise ValueError("Unknown withdrawal reason")
        reason = reason.strip().lower()
        if not isinstance(keep_data, bool):
            raise ValueError("Choose whether to keep the participant's data")
        try:
            withdrawn = date.fromisoformat(withdrawal_date)
            current = date.fromisoformat(today)
            enrolled = date.fromisoformat(person["enrolment_date"])
        except (TypeError, ValueError) as error:
            raise ValueError("Dates must be valid YYYY-MM-DD dates") from error
        if withdrawn.isoformat() != withdrawal_date or current.isoformat() != today:
            raise ValueError("Dates must use YYYY-MM-DD")
        if not enrolled <= withdrawn <= current:
            raise ValueError("Withdrawal must be between enrolment and today")
        if reason == "adverse event" and not any(
                event["participant_id"] == participant_id for event in adverse_events
        ):
            raise ValueError("No adverse event reported for this participant")

        to_cancel = []
        for visit in visits:
            if visit["participant_id"] == participant_id and visit["status"] == "Scheduled":
                if date.fromisoformat(visit["scheduled_date"]) > withdrawn:
                    to_cancel.append(visit)

        retain = keep_data or reason == "death"
        person.update(status="Withdrawn", withdrawal_date=withdrawal_date,
                      withdrawal_reason=reason, keep_data=retain)
        if not retain:
            person["name"] = "Anonymised"
        for visit in to_cancel:
            visit["status"] = "Cancelled"
        return len(to_cancel)

    # P7: Re-consent a participant to a new consent version.
    def reconsent_participant(self, participant_id, new_version,
                              consent_date, today):
        person = self.find_participant(participant_id)
        if person is None:
            raise ValueError("Participant not found")
        if person["status"] != "Enrolled":
            raise ValueError("Only enrolled participants can re-consent")
        study = self.study_manager.find_study(person.get("study_id"))
        if study is None:
            raise ValueError("Enrolled study not found")
        version = study.get("consent_version", "1.0")
        if new_version != version:
            raise ValueError("Use the current study form version")
        updated_on = study.get("consent_updated_on")
        if not updated_on:
            raise ValueError("No form update recorded")
        signings = [entry for entry in person.get("consents", [])
                    if entry["study_id"] == study["study_id"]]
        if any(entry["version"] == version for entry in signings):
            raise ValueError("Participant already signed the current version")
        retired = study.get("retired_consent_versions", [])
        if not any(entry["version"] in retired for entry in signings):
            raise ValueError("No consent to an earlier form for this study")

        try:
            signed = date.fromisoformat(consent_date)
            current = date.fromisoformat(today)
            updated = date.fromisoformat(updated_on)
        except (TypeError, ValueError) as error:
            raise ValueError("Invalid re-consent date") from error
        if signed.isoformat() != consent_date or current.isoformat() != today:
            raise ValueError("Dates must use YYYY-MM-DD")
        if not updated <= signed <= current:
            raise ValueError("Signing must be between the form update and today")
        timing = "Late" if (signed - updated).days > 14 else "On time"
        person["consents"].append({
            "study_id": study["study_id"], "version": version,
            "consent_date": consent_date, "timeliness": timing,
        })
        return timing

    # P8: Generate a code for a participant.
    def generate_participant_code(self, participant_id, today):
        person = self.find_participant(participant_id)
        if person is None:
            raise ValueError("Participant not found")
        if person["status"] != "Enrolled":
            raise ValueError("Only enrolled participants can be given a code")
        site = person.get("site_name")
        if not isinstance(site, str) or not site.strip():
            raise ValueError("Participant must have a site")
        study_id = person.get("study_id")
        if not study_id:
            raise ValueError("Participant must have a study ID")
        if person.get("participant_code"):
            return person["participant_code"]

        prefix = "".join(letter for letter in site if letter.isalpha())[:3].upper()
        if len(prefix) != 3:
            raise ValueError("Site name must supply a three-letter prefix")

        try:
            issued = date.fromisoformat(today)
            birth = date.fromisoformat(person["date_of_birth"])
        except (TypeError, ValueError) as error:
            raise ValueError("Dates must be valid YYYY-MM-DD dates") from error
        if issued.isoformat() != today or issued < birth:
            raise ValueError("Invalid date for issuing a participant code")
        age = issued.year - birth.year
        if (issued.month, issued.day) < (birth.month, birth.day):
            age -= 1

        for upper_age, band in ((17, "A"), (30, "B"), (45, "C"),
                                (60, "D"), (75, "E")):
            if age <= upper_age:
                break
        else:
            band = "F"

        code = f"{study_id}-{prefix}-{participant_id}-{band}"
        person["participant_code"] = code
        return code

    # P9: Search participants by study, status or age.
    def search_participants(self, study_id, status, min_age, max_age,
                            today):
        if status is not None and status not in PARTICIPANT_STATUSES:
            raise ValueError("Unknown participant status")
        for limit in (min_age, max_age):
            if limit is not None and (type(limit) is not int or not 0 <= limit <= 120):
                raise ValueError("Age filters must be whole numbers from 0 to 120")
        if min_age is not None and max_age is not None and min_age > max_age:
            raise ValueError("Minimum age cannot exceed maximum age")

        filter_age = min_age is not None or max_age is not None
        if filter_age:
            try:
                current = date.fromisoformat(today)
            except (TypeError, ValueError) as error:
                raise ValueError("Search date must be a valid YYYY-MM-DD date") from error
            if current.isoformat() != today:
                raise ValueError("Search date must use YYYY-MM-DD")

        matches = []
        for person in self.participants:
            if study_id is not None and person.get("study_id") != study_id:
                continue
            if status is not None and person["status"] != status:
                continue
            if filter_age:
                birth = date.fromisoformat(person["date_of_birth"])
                age = current.year - birth.year
                if (current.month, current.day) < (birth.month, birth.day):
                    age -= 1
                if min_age is not None and age < min_age:
                    continue
                if max_age is not None and age > max_age:
                    continue
            matches.append(person["participant_id"])

        return sorted(matches, key=lambda participant_id: int(participant_id[1:]))
