# 5. Dashboard Guide

## 5.1 Matching Method

For each vacancy, the system computes a score from 0 to 100:

```
match_score = 100 × ( w_skills   × skills_score
                    + w_course   × course_score
                    + w_location × location_score
                    + w_category × category_score )
```

| Component | How it is computed | Default weight |
|---|---|---|
| `skills_score` | Required skills the graduate has ÷ total required skills | 0.60 |
| `course_score` | 1 if the graduate's course is among the vacancy's preferred courses, else 0 | 0.20 |
| `location_score` | 1 if the vacancy location equals the preferred location, else 0 | 0.10 |
| `category_score` | 1 if the vacancy category equals the preferred category, else 0 | 0.10 |

**Skills gap** for a vacancy = required skills − graduate skills.

**Worked example.** A graduate with skills *python* and *excel* applies to a vacancy requiring *python; excel; data analysis; communication*, in the same location and category, with a matching course:

- skills_score = 2 ÷ 4 = 0.50, course = 1, location = 1, category = 1
- match_score = 100 × (0.60×0.50 + 0.20 + 0.10 + 0.10) = **70**
- Missing skills: data analysis, communication

Document in your paper why you chose these weights. Change them in `DEFAULT_WEIGHTS` in `src/matching.py`, and test several profiles to show the effect.

**Possible improvement:** use TF-IDF and cosine similarity (scikit-learn) between the profile's skills text and the vacancy description to catch related terms.

## 5.2 Pages

| Page | Contents |
|---|---|
| Dashboard | KPI cards; in-demand skills chart; vacancies by category chart; top recommended jobs |
| My Profile | Course, skills, preferred location and category; completeness bar |
| Find Jobs | Category filter; minimum score slider (sidebar); ranked table |
| Skills Gap | Choose a job; see match score, skills you have, skills to strengthen |
| Reports | Preview and download matches as CSV |

## 5.3 KPI Definitions

| KPI | Formula |
|---|---|
| Vacancies loaded | Rows in the vacancy file after cleaning |
| Profile completeness | Filled profile fields ÷ total profile fields |
| Recommended matches | Vacancies with a match score at or above the chosen threshold |

## 5.4 Code Map

| File | Role |
|---|---|
| `app.py` | Streamlit pages and layout |
| `src/matching.py` | `normalize_skill`, `parse_skills`, `score_job`, `rank_jobs`, `top_skills` |
| `tests/test_matching.py` | Automated tests of the matching logic |
| `data/sample/jobs_sample.csv` | Illustrative vacancy data |

## 5.5 Using Real Data

1. Collect vacancies from approved sources into `data/raw/`.
2. Clean them following [Data Dictionary §4.5](04-data-dictionary.md) and save to `data/processed/jobs.csv`.
3. In `app.py`, change the default path in `load_jobs()` to `data/processed/jobs.csv`.
4. Re-run the app and the tests.

## 5.6 Build Order

1. Run the starter app with the sample data.
2. Collect and clean real vacancy data.
3. Tune weights and test with at least five different profiles.
4. Add data-quality checks and an admin upload page if needed.
5. Run the tests in [Testing and Evaluation](06-testing-and-evaluation.md).
6. Capture screenshots into `docs/screenshots/` and deploy.

## 5.7 Dashboard Disclaimer

> Match scores show similarity between your profile and vacancy requirements. They are not a prediction of hiring outcomes.
