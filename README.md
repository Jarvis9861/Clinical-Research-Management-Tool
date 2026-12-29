# Clinical Research Management Tool

CO3095 Software Measurement and Quality Assurance – Group Coursework (Project 33)

Group 13:
- Michaela Ihekwoaba – mi243
- Shiv Odedra – so259
- Haries Sathyamurthy – hs621
- Gori Kadejoh – gk249

## Project Description

The Clinical Research Management Tool is a text-based Python application for managing clinical trials. It allows users to:

- set up and manage studies
- register and enrol participants
- schedule visits and collect participant data
- monitor participant safety

We chose to create a tool that specialises in managing clinical trials, as this is the main function of clinical research management systems.

Data is stored in a text file, as required by the coursework brief.

## Modules

The system is divided into four modules, one per team member:

#### Study Management – Gori Kadejoh
This module handles the set-up and lifecycle of a study. Users can create a study, define its eligibility criteria, add treatment arms and recruitment sites, assign staff roles, and move the study through its stages from planning to recruitment, active and closed.

#### Participant Management – Shiv Odedra
This module handles everything about the people taking part in a study. Users can register participants, check them against a study's eligibility criteria, record their consent, enrol them at a site, allocate them to a treatment arm, and withdraw them if needed.

#### Visit Management – Michaela Ihekwoaba
This module handles the scheduled visits that participants attend during a study. Users can create a visit schedule, record when visits happen and whether they were on time, enter vital signs with range checks, raise and resolve data queries, and track each participant's attendance.

#### Safety Management – Haries Sathyamurthy
This module handles participant safety throughout a study. Users can report adverse events, work out how quickly each event must be reported, assess whether the study drug caused it, record drug dispensing, apply dose changes, and check whether the study should be stopped.

## Sprint Plan

The project follows the Scrum framework with two sprints.

| Sprint | Dates |
|---|---|
| Sprint 1 | 19 December – 28 December 2026 |
| Sprint 2 | 29 December 2026 – 4 January 2027 |

## Development Process

- User stories are tracked on the GitHub Project board.
- Each user story is developed on its own branch, linked to its issue.
- Changes are merged into `main` through reviewed pull requests.
- Story points are estimated using Planning Poker.
- Tests are in each member's package: studentid/test/blackbox/technique and studentid/test/whitebox/technique.

## Setup and Usage

Added when the code is in place.
