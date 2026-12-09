# 4. Data Dictionary

## 4.1 Job vacancy table: `data/processed/jobs.csv`

| Column | Type | Required | Example | Description |
|---|---|---|---|---|
| `job_id` | text | Yes | J001 | Unique identifier |
| `title` | text | Yes | Junior Data Analyst | Position title |
| `employer` | text | No | Sample Company A | Employer name |
| `location` | text | Yes | Butuan City | City or province |
| `category` | text | Yes | Information Technology | Broad job family |
| `education_level` | text | No | Bachelor's degree | Minimum education |
| `preferred_course` | text | No | BS Information Systems; BS Computer Science | Courses preferred; separate with `;` |
| `required_skills` | text | Yes | python; excel; data analysis | Skills required; separate with `;` |
| `source` | text | Yes | PhilJobNet | Where the vacancy came from |
| `date_collected` | date | Yes | 2026-12-01 | When the vacancy was collected |

## 4.2 Graduate profile (session only)

| Field | Type | Example | Description |
|---|---|---|---|
| `course` | text | BS Information Systems | Graduate's program |
| `skills` | list of text | python, excel | Skills the graduate has |
| `preferred_location` | text | Butuan City | Preferred place of work |
| `preferred_category` | text | Information Technology | Preferred job family |

## 4.3 Match result (computed)

| Field | Type | Description |
|---|---|---|
| `match_score` | number 0–100 | Weighted similarity score |
| `matched_skills` | list | Required skills the graduate has |
| `missing_skills` | list | Required skills the graduate lacks |

## 4.4 Data sources

| Source | Use | Notes |
|---|---|---|
| PhilJobNet job vacancies portal | Vacancy titles, locations, requirements | Public portal. Confirm terms of use and get permission before bulk collection |
| PSA labor statistics | Labor-market context | National indicators, not graduate-specific |
| Occupation and skills references | Standard skill vocabulary | Check each dataset's license |
| `data/sample/jobs_sample.csv` | Development and testing | Illustrative only |

## 4.5 Cleaning rules

1. Lowercase and trim all skill text.
2. Split skills on `;`, `,`, or `|`.
3. Map synonyms to one standard term using `SKILL_ALIASES` in `src/matching.py`.
4. Remove duplicate and empty skills.
5. Drop vacancies with no title, location, or skills, and report how many were dropped.
6. Always record `source` and `date_collected`.

## 4.6 Data quality checklist

- [ ] No duplicate `job_id` values
- [ ] No empty `title` or `required_skills`
- [ ] Skill names use consistent spelling
- [ ] `date_collected` is filled for every row
- [ ] No personal data in any file
