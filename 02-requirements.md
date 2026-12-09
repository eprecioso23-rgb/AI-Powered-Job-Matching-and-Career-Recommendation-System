# 2. Requirements

## 2.1 Problem Identification

Job and skills information may be distributed across multiple sources. Graduates need a clearer way to compare their profiles with vacancies.

## 2.2 Feasibility

| Type | Assessment |
|---|---|
| Operational | Supports career exploration for graduating students and career staff |
| Technical | Python, Streamlit, and Pandas are free and well documented |
| Economic | Open-source stack; free hosting is available on Streamlit Community Cloud |
| Schedule | Built in stages: data, matching, dashboard, evaluation |

## 2.3 Actors

| Actor | Description |
|---|---|
| Administrator | Uploads and maintains datasets |
| Student | Enters a profile, views matches, skills gaps, and reports |
| Career office personnel | Views aggregated job demand and common skills gaps |

## 2.4 Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The system shall load job-vacancy data from CSV files | High |
| FR-02 | The system shall clean and normalize skill text | High |
| FR-03 | The system shall let a user enter a profile (course, skills, location, category) | High |
| FR-04 | The system shall compute a match score for each vacancy | High |
| FR-05 | The system shall rank vacancies from highest to lowest score | High |
| FR-06 | The system shall filter results by category, location, and minimum score | High |
| FR-07 | The system shall show matched and missing skills for a selected job | High |
| FR-08 | The system shall display KPI cards and charts of job and skill demand | High |
| FR-09 | The system shall export recommended matches as CSV | Medium |
| FR-10 | The administrator shall be able to replace or add datasets | Medium |
| FR-11 | The system shall display a disclaimer that scores are not hiring predictions | Medium |

## 2.5 Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Usability | A first-time user can create a profile and view matches without training |
| NFR-02 | Performance | Results for up to 5,000 vacancies appear within a few seconds |
| NFR-03 | Security and privacy | No personal or sensitive student data is stored or committed |
| NFR-04 | Reliability | Missing or malformed data rows are skipped and reported, not crashing the app |
| NFR-05 | Maintainability | Matching logic is separate from the interface (`src/matching.py`) and covered by tests |
| NFR-06 | Portability | Runs on any computer with Python 3.10 or later |

## 2.6 Use Cases

| ID | Use case | Actor | Main flow |
|---|---|---|---|
| UC-01 | Manage profile | Student | Open My Profile, enter course and skills, choose preferences, view completeness |
| UC-02 | Find matching jobs | Student | Open Find Jobs, set filters and minimum score, view ranked list |
| UC-03 | View skills gap | Student | Open Skills Gap, choose a job, view matched and missing skills |
| UC-04 | View labor-market analytics | Student, Career personnel | Open Dashboard, view KPIs, in-demand skills, and category charts |
| UC-05 | Export report | Student, Career personnel | Open Reports, review table, download CSV |
| UC-06 | Maintain datasets | Administrator | Replace the data file, run validation, confirm vacancies loaded |

### UC-02 detail

| Item | Description |
|---|---|
| Precondition | A vacancy dataset is loaded |
| Main flow | 1. User sets a minimum score. 2. System scores every vacancy. 3. System ranks and displays results. 4. User optionally filters by category |
| Alternative flow | If the profile is empty, all scores are 0 and the system shows a prompt to complete the profile |
| Postcondition | A ranked list is displayed |

## 2.7 Data Handling Rule

Use public or authorized secondary datasets and avoid unnecessary personal or sensitive student data.
