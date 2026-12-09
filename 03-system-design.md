# 3. System Design

## 3.1 Conceptual Framework (Input–Process–Output)

```mermaid
flowchart LR
    subgraph INPUT
      A1[Graduate profile fields]
      A2[Job vacancy datasets]
      A3[Skills and qualification data]
      A4[Labor-market reports]
    end
    subgraph PROCESS
      B1[Data loading and cleaning]
      B2[Skills normalization]
      B3[Profile–vacancy comparison]
      B4[Recommendation ranking]
      B5[Dashboard aggregation]
    end
    subgraph OUTPUT
      C1[Ranked job matches]
      C2[Career recommendations]
      C3[Skills-gap summaries]
      C4[In-demand skills charts]
      C5[Downloadable reports]
    end
    INPUT --> PROCESS --> OUTPUT
```

SDLC support: requirements analysis → system design → prototype development → testing and evaluation.

## 3.2 Architecture

```mermaid
flowchart TB
    U[Student / Career office / Admin] --> UI[Streamlit interface: app.py]
    UI --> M[Matching engine: src/matching.py]
    UI --> D[(CSV data files: data/)]
    M --> D
    M --> UI
```

| Layer | Component | Responsibility |
|---|---|---|
| Presentation | `app.py` (Streamlit) | Pages, filters, charts, downloads |
| Logic | `src/matching.py` | Skill normalization, scoring, ranking, skills gap |
| Data | `data/*.csv` | Vacancy and (optional) reference data |

## 3.3 Data Flow

```mermaid
flowchart LR
    Admin[Administrator] -->|uploads / maintains datasets| Sys[System]
    Sys -->|cleans, normalizes and matches| Sys
    Sys -->|matches, trends and reports| Stu[Student / Career office]
    Stu -->|profile| Sys
```

## 3.4 Data Model

```mermaid
erDiagram
    JOB {
        string job_id PK
        string title
        string employer
        string location
        string category
        string education_level
        string preferred_course
        string required_skills
        string source
        date date_collected
    }
    PROFILE {
        string course
        string skills
        string preferred_location
        string preferred_category
    }
    MATCH_RESULT {
        string job_id FK
        float match_score
        string matched_skills
        string missing_skills
    }
    PROFILE ||--o{ MATCH_RESULT : produces
    JOB ||--o{ MATCH_RESULT : scored_in
```

`PROFILE` and `MATCH_RESULT` exist only in the user's session. Only `JOB` is stored in a file.

## 3.5 Modules

| Module | Purpose | Location |
|---|---|---|
| Profile | Collect graduate information | `app.py` → My Profile |
| Vacancy data | Load and filter job postings | `app.py` → `load_jobs()` |
| Matching engine | Score and rank vacancies | `src/matching.py` |
| Career recommendations | Show top matches above a threshold | Dashboard, Find Jobs |
| Skills gap | List missing skills per job | Skills Gap |
| Analytics | Skill and category demand | Dashboard |
| Reports | CSV export | Reports |
| Admin | Replace data files and validate | `data/` folder (manual in the prototype) |

## 3.6 Interface Layout (wireframe)

```
+--------------------------------------------------------------+
| Career Dashboard                                              |
+-------------+------------------------------------------------+
| NAVIGATION  | [Vacancies loaded] [Profile complete] [Matches] |
| Dashboard   |------------------------------------------------|
| My Profile  | In-demand skills (bar)   | Vacancies by category |
| Find Jobs   |------------------------------------------------|
| Skills Gap  | Recommended jobs                               |
| Reports     |   Job title             Match                  |
|             |   Junior Data Analyst   92%                    |
+-------------+------------------------------------------------+
```

The figures in the original proposal wireframe were illustrative, not real results.
