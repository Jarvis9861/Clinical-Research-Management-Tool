# User Stories - Clinical Research Management Tool

## Studies - Gori Kadejoh

### S1 - Create study (Sprint 1)
As a study coordinator, I want to create a new study, so that it can be set up before recruitment starts.

Acceptance criteria:
- The title must not be empty, must be under 100 characters, and must not match an existing study's title.
- The phase must be 1, 2, 3 or 4.
- The start and end dates must be valid dates, and the end date must be after the start date.
- The target number of participants must be a whole number between 1 and 1000.
- If anything is invalid, the user sees a clear error message.
- A new study starts in "Planning" status and is given an ID like S001.

### S2 - Change study status (Sprint 1)
As a principal investigator, I want to move a study through its stages, so that only properly set-up studies can recruit.

Acceptance criteria:
- A study can only move forward one stage at a time: Planning, Recruiting, Active, Closed, Archived.
- A study can't move to Recruiting until its eligibility criteria, at least one arm and at least one site are set up.
- A study can't move to Active until at least one participant is enrolled.
- An archived study can't be changed.
- Choosing the status the study already has, or a status that doesn't exist, shows an error.

### S3 - Set eligibility criteria (Sprint 1)
As a principal investigator, I want to define who can join a study, so that only suitable participants are enrolled.

Acceptance criteria:
- Criteria can only be set while the study is in Planning.
- The minimum and maximum age must be whole numbers between 0 and 120, and the minimum can't be higher than the maximum.
- Sex can be "Any", "M" or "F".
- Up to 10 excluded medical conditions can be listed.
- Invalid values show an error message and nothing is saved.

### S4 - Add study arm (Sprint 1)
As a study coordinator, I want to add treatment arms with allocation ratios, so that participants can be randomised.

Acceptance criteria:
- Arms can only be added while the study is in Planning.
- Each arm needs a name (up to 30 characters) that isn't already used in the study.
- The ratio must be a whole number from 1 to 5.
- A study can have at most 4 arms.
- A placebo arm must have a ratio of 1.

### S5 - Add site (Sprint 1)
As a study coordinator, I want to add recruitment sites with a capacity, so that enrolment is spread across hospitals.

Acceptance criteria:
- Sites can't be added to a closed or archived study.
- Each site needs a name that isn't already used in the study.
- A study can have at most 10 sites.
- A site's capacity must be at least 1 and no more than the study's target number of participants.
- The total capacity of all sites can't be more than twice the study's target.

### S6 - Assign staff (Sprint 2)
As a principal investigator, I want to assign staff roles to a study, so that responsibilities are clear.

Acceptance criteria:
- Staff can't be assigned to a closed or archived study.
- The role must be PI, Coordinator, Nurse or Pharmacist, and each person can only have one role per study.
- A study can have 1 PI, up to 2 coordinators and up to 5 nurses.
- A pharmacist can only be added once the study has a PI.

### S7 - Close study (Sprint 2)
As a principal investigator, I want to close a study only when nothing is left open, so that the data is complete.

Acceptance criteria:
- Only an active study with participants can be closed.
- The study can't be closed while any participant is still enrolled, any visit is still scheduled, or any adverse event or data query is still open.
- The closing date can't be before the study's start date.
- If the study can't be closed, the user is told why.

### S8 - Search studies (Sprint 2)
As a study coordinator, I want to search studies by phase, status and keyword, so that I can find a study quickly.

Acceptance criteria:
- The user can filter by phase, status, a keyword in the title, or any mix of these.
- With no filters, all studies are shown.
- The keyword search ignores upper and lower case, and the keyword can't be empty or over 50 characters.
- An invalid phase or status shows an error.
- Results are listed in order of study ID.

### S9 - Study summary report (Sprint 2)
As a principal investigator, I want a summary of a study's progress, so that I can report to the sponsor.

Acceptance criteria:
- The summary shows the study's title, status, number of participants enrolled, withdrawn and completed, and number of adverse events (and how many were serious).
- It shows recruitment as a percentage of the target.
- It gives a recruitment label: Target met (100% or more), On track (75% or more), Behind (25% or more) or At risk (below 25%).

## Participants - Shiv Odedra

### P1 - Register participant (Sprint 1)
As a research nurse, I want to register a new participant, so that they can be screened for studies.

Acceptance criteria:
- The name must not be empty, must not contain numbers, and must be under 60 characters.
- The date of birth must be a valid date, not in the future, and give an age of 120 or under.
- Sex must be "M" or "F".
- Any existing medical conditions can be listed.
- A participant with the same name and date of birth can't be registered twice.
- A new participant is given an ID like P001 and the status "Registered".

### P2 - Check eligibility (Sprint 1)
As a research nurse, I want to check a participant against a study's criteria, so that only eligible people are enrolled.

Acceptance criteria:
- The study must be recruiting and have its eligibility criteria set.
- A participant who has withdrawn, or is already enrolled in a study, isn't eligible.
- The participant's age must be within the study's age range.
- Their sex must match the study's criteria, unless the study accepts any.
- They must not have any of the study's excluded conditions.
- The result says either "Eligible" or the reason they aren't.

### P3 - Record consent (Sprint 1)
As a research nurse, I want to record a participant's signed consent, so that no one is enrolled without it.

Acceptance criteria:
- Consent can't be recorded for a withdrawn participant.
- The consent form version must match the study's current version.
- The consent date can't be in the future or more than 30 days ago.
- A witness name is required, and the witness can't be the participant.

### P4 - Enrol participant (Sprint 1)
As a research nurse, I want to enrol a consented, eligible participant at a site, so that they can start the study.

Acceptance criteria:
- The participant must have given consent for this study and pass the eligibility check.
- The site must belong to the study and must not be full.
- The study must not already have reached its target number of participants.
- Enrolment can't happen before the study's start date.
- If enrolment fails, the user is told why.

### P5 - Randomise participant (Sprint 1)
As a study coordinator, I want enrolled participants allocated to arms according to the ratios, so that the groups stay balanced.

Acceptance criteria:
- Only enrolled participants who haven't been allocated yet can be randomised.
- The study must have at least one arm.
- The participant is placed in the arm that is furthest below its share based on the ratios (so a 2:1 study puts twice as many in the first arm).
- If two arms are equally balanced, the first one is chosen, so the result is always predictable.

### P6 - Withdraw participant (Sprint 2)
As a principal investigator, I want to withdraw a participant with a reason, so that the trial record stays accurate.

Acceptance criteria:
- Only enrolled participants can be withdrawn.
- The reason must be one of: adverse event, participant choice, lost to follow-up, investigator decision or death.
- Withdrawing for an adverse event requires an adverse event to have been reported for them.
- The withdrawal date can't be in the future or before they enrolled.
- The user can choose whether to keep the participant's data; if not, their name is anonymised. Data is always kept if the reason is death.
- Any future visits are cancelled.

### P7 - Re-consent participant (Sprint 2)
As a research nurse, I want to re-consent participants when the consent form is updated, so that everyone is on the current version.

Acceptance criteria:
- Only enrolled participants who are on an older consent version can be re-consented.
- The new version must match the study's current consent form.
- The date can't be in the future or before the form was updated.
- If re-consent happens more than 14 days after the form was updated, it is marked as late.

### P8 - Generate participant code (Sprint 2)
As a data manager, I want a pseudonymised code for each participant, so that reports never show real names.

Acceptance criteria:
- Only enrolled participants with a site can be given a code.
- The code is made from the study ID, the first 3 letters of the site, the participant ID and an age band letter, for example S001-LEI-P004-C.
- Age bands are: A (under 18), B (18-30), C (31-45), D (46-60), E (61-75) and F (over 75).

### P9 - Search participants (Sprint 2)
As a research nurse, I want to search participants by study, status and age, so that I can find the right people quickly.

Acceptance criteria:
- The user can filter by study, status, minimum age, maximum age, or any mix of these.
- Ages must be between 0 and 120, and the minimum can't be higher than the maximum.
- An invalid status shows an error.
- Matching participant IDs are listed in order.

## Visits - Michaela Ihekwoaba

### V1 - Schedule visits (Sprint 1)
As a study coordinator, I want to create a participant's visit schedule, so that every visit is planned.

Acceptance criteria:
- Visits can only be scheduled for an enrolled participant who doesn't already have a schedule.
- The user gives the days of each visit after the start date (for example 0, 7, 28): up to 12 visits, in increasing order, no negative days.
- The user sets how many days early or late a visit is allowed to be (0 to 14).
- Each visit is created with its date and a visit number.

### V2 - Check visit window (Sprint 1)
As a research nurse, I want to know whether a visit is early, on time or late, so that problems are spotted.

Acceptance criteria:
- Visits that are already completed or missed can't be checked.
- The result is one of: on time, early or late (within the allowed window), or too early or too late (outside the window).

### V3 - Record visit (Sprint 1)
As a research nurse, I want to record that a visit happened, so that the participant's progress is tracked.

Acceptance criteria:
- Only scheduled visits can be recorded, and not for withdrawn participants or locked records.
- The visit date can't be in the future or before the participant enrolled.
- Visits must be recorded in order; the previous visit can't still be scheduled.
- If the visit was outside the allowed window, it is flagged as a protocol deviation.

### V4 - Record vitals (Sprint 1)
As a research nurse, I want to enter vital signs with range checks, so that impossible values are not stored.

Acceptance criteria:
- Vitals can only be entered for a completed visit that isn't locked.
- All five values must be numbers within sensible ranges: systolic 50-250, diastolic 30-150, heart rate 30-220, temperature 34-42 and weight 20-300.
- Systolic blood pressure must be higher than diastolic.
- Any invalid value shows an error and nothing is saved.

### V5 - Triage vitals (Sprint 1)
As a principal investigator, I want an alert level for each set of vitals, so that unwell participants are followed up.

Acceptance criteria:
- All five vitals must be present.
- Critical: very high blood pressure (180/120 or above), very low systolic (80 or below), high fever (39.5 or above) or very fast heart rate (140 or above).
- High: blood pressure 140/90 or above, fever 38 or above, or heart rate over 100.
- Moderate: heart rate under 50 or systolic 90 or below.
- Otherwise the level is Normal.

### V6 - Mark missed visits (Sprint 2)
As a study coordinator, I want overdue visits marked as missed automatically, so that protocol deviations are recorded.

Acceptance criteria:
- The participant must be enrolled or withdrawn and have visits scheduled.
- Any scheduled visit that is past its allowed window is marked as missed and flagged as a deviation.
- Locked visits are left alone.
- If the participant has withdrawn, all their remaining visits are marked as missed without a deviation.
- The user is told how many visits were marked.

### V7 - Raise data query (Sprint 2)
As a data manager, I want to raise a query on a suspicious value, so that the site can check it.

Acceptance criteria:
- A query can only be raised on a vital sign that has been recorded on a completed, unlocked visit.
- A message (up to 200 characters) and the name of the person raising it are required.
- There can't already be an open query on the same value.
- The query is given an ID like Q001.

### V8 - Resolve data query (Sprint 2)
As a research nurse, I want to answer a data query and correct the value if needed, so that the data is clean.

Acceptance criteria:
- Only open queries on unlocked visits can be resolved.
- A resolution note and the name of the person resolving it are required, and it must be a different person from whoever raised it.
- If a corrected value is given, it must pass the same range checks as when vitals are entered.
- Once resolved, the query is marked as resolved.

### V9 - Calculate compliance (Sprint 2)
As a principal investigator, I want each participant's visit attendance as a percentage, so that poor attendance is addressed.

Acceptance criteria:
- Compliance is the percentage of visits due so far that were completed.
- If no visits are due yet, the result is "Not started".
- The label is Excellent (90% or more), Good (75% or more), Poor (50% or more) or Non-compliant (below 50%).

## Safety - Haries Sathyamurthy

### A1 - Report adverse event (Sprint 1)
As a research nurse, I want to report an adverse event, so that participant safety is monitored.

Acceptance criteria:
- Events can only be reported for enrolled participants.
- A description (up to 300 characters) is required.
- The grade must be 1 to 5, and the user must say whether it is serious. Grade 4 and 5 events are always serious.
- The start date of the event can't be in the future or before the participant enrolled.
- The event is given an ID like AE001 and starts as open.

### A2 - Get reporting deadline (Sprint 1)
As a safety officer, I want to know how quickly each event must be reported, so that no deadline is missed.

Acceptance criteria:
- Causality must be assessed before a deadline can be given.
- Serious events related to the drug: 7 days if fatal or life-threatening (grade 5 or 4), otherwise 15 days.
- Serious events not related to the drug: 30 days.
- Non-serious grade 3 events: 30 days.
- Other non-serious events: 90 days if related, otherwise in the annual report.
- (These deadlines are our team's own rules for the system.)

### A3 - Assess causality (Sprint 1)
As a principal investigator, I want to record how likely it is that the study drug caused an event, so that reporting is correct.

Acceptance criteria:
- Causality can only be assessed once per event.
- The user enters how many days since the last dose, whether symptoms stopped when the drug was stopped, whether they came back when restarted, and whether there's another likely cause.
- The result is one of: unrelated, unlikely, possible, probable or definite, based on those answers (for example, more than 60 days since the dose is always unrelated).

### A4 - Record dispensing (Sprint 1)
As a pharmacist, I want to record study drug given to each participant, so that stock is accounted for.

Acceptance criteria:
- Drug can only be given to enrolled participants who have been allocated to an arm.
- Placebo arm participants can only get placebo, and other participants can't get placebo.
- The quantity must be 1 to 90 and can't be more than the stock left.
- A participant can't be given drug again within 7 days.
- The remaining stock is updated and shown.

### A5 - Calculate dose change (Sprint 1)
As a principal investigator, I want the protocol's dose rules applied after an event, so that dosing is safe and consistent.

Acceptance criteria:
- The current dose must be above 0, the grade 1 to 5, and the number of previous reductions 0 or more.
- If the event isn't related to the drug, or is grade 1, the dose stays the same.
- Grade 2: dose stays the same, or is reduced by 25% after 2 previous reductions.
- Grade 3: dose is halved, or stopped after 2 previous reductions.
- Grade 4 or 5: the drug is stopped.

### A6 - Check stopping rules (Sprint 2)
As a safety officer, I want to check the study's stopping rules, so that a harmful trial is stopped quickly.

Acceptance criteria:
- Only recruiting or active studies can be checked.
- The rate of serious events is worked out for each arm.
- Stop: any arm has a fatal related event, or more than 20% serious events.
- Review: any arm has more than 10% serious events, or one arm's rate is more than double another's.
- Otherwise the study continues.

### A7 - Update adverse event outcome (Sprint 2)
As a research nurse, I want to follow up an adverse event until it resolves, so that every event has an outcome.

Acceptance criteria:
- Only open events can be updated.
- The outcome must be one of: ongoing, recovering, resolved, resolved with lasting effects, or fatal.
- The outcome date can't be in the future or before the event started.
- Resolved and fatal outcomes close the event; a fatal outcome also sets the event to grade 5 and serious.

### A8 - Log action (Sprint 2)
As a sponsor auditor, I want every important action logged with the person and their role, so that there is a full audit trail.

Acceptance criteria:
- Each log entry records the user's name, role, action, what it was done to, and the date.
- The action must be one of: create, update, close, dispense or unblind.
- Only a PI can close or unblind, only a pharmacist can dispense, and a pharmacist can't create or update records.
- Actions a role isn't allowed to do are refused and not logged.

### A9 - Export safety report (Sprint 2)
As a safety officer, I want to export a study's safety summary to a text file, so that it can be sent to the ethics committee.

Acceptance criteria:
- The file name must end in .txt.
- The report lists the study's adverse events and counts them by grade, by serious or not, and by open or resolved.
- If there are no events, the file says "No adverse events reported".
