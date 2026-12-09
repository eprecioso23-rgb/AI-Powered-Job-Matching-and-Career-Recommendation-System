# 6. Testing and Evaluation

The study evaluates the prototype for **functionality**, **usability**, and **matching relevance**.

## 6.1 Automated Tests

Run from the repository root:

```bash
pytest
```

| Test | Checks |
|---|---|
| `test_parse_skills_normalizes_and_dedupes` | Spelling variants and duplicates are merged |
| `test_full_match_scores_100` | A perfect match scores 100 |
| `test_missing_skills_reported` | Missing skills are listed correctly |
| `test_ranking_is_sorted_descending` | Results are ordered from highest score |
| `test_empty_profile_does_not_crash` | An empty profile gives zero scores, no error |
| `test_top_skills_counts` | Skill demand counts are correct |

## 6.2 Functionality Test Cases

Fill in the *Actual result* and *Pass/Fail* columns during testing.

| ID | Feature | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC-01 | Load data | Start the app | Dashboard shows the number of vacancies in the file | | |
| TC-02 | Profile entry | Enter course, skills, location, category | Completeness shows 100% | | |
| TC-03 | Empty profile | Open Find Jobs with no profile | No crash; scores are 0 | | |
| TC-04 | Ranking | Enter a profile and open Find Jobs | Highest scores appear first | | |
| TC-05 | Score threshold | Move the minimum score slider up | Fewer jobs are listed | | |
| TC-06 | Category filter | Pick one category | Only that category is listed | | |
| TC-07 | Skills gap | Select a job on Skills Gap | Matched and missing skills are shown | | |
| TC-08 | Skill spelling | Enter "MS Excel" as a skill | Treated as "excel" | | |
| TC-09 | Charts | Open Dashboard | Skills and category charts display | | |
| TC-10 | Export | Click Download on Reports | A CSV file downloads and opens correctly | | |
| TC-11 | Bad data row | Add a row with no skills to the data | Row is skipped or scored 0, app keeps running | | |
| TC-12 | Browser/phone | Open the app on a phone | Pages remain readable | | |

**Result summary:** Passed ___ of ___ test cases (___%).

## 6.3 Usability Evaluation

**Respondents:** [number] graduating students and [number] career personnel.
**Procedure:** each respondent completes the tasks below, then answers the questionnaire.

**Tasks**

1. Create a profile.
2. Find the three best-matching jobs.
3. Find which skills are missing for one job.
4. Download a report.

**System Usability Scale (SUS).** Rate each statement from 1 (strongly disagree) to 5 (strongly agree).

| # | Statement |
|---|---|
| 1 | I think that I would like to use this system frequently. |
| 2 | I found the system unnecessarily complex. |
| 3 | I thought the system was easy to use. |
| 4 | I think that I would need the support of a technical person to be able to use this system. |
| 5 | I found the various functions in this system were well integrated. |
| 6 | I thought there was too much inconsistency in this system. |
| 7 | I would imagine that most people would learn to use this system very quickly. |
| 8 | I found the system very cumbersome to use. |
| 9 | I felt very confident using the system. |
| 10 | I needed to learn a lot of things before I could get going with this system. |

**SUS scoring:** for odd-numbered items, subtract 1 from the rating; for even-numbered items, subtract the rating from 5. Add the ten values and multiply by 2.5. The result is a score from 0 to 100. Average the scores of all respondents. A commonly cited benchmark is an average of about 68.

**Open questions:** What did you like most? What was confusing? What would you add?

## 6.4 Matching Relevance Evaluation

1. Prepare 5 to 10 sample profiles that reflect different courses and skill sets.
2. For each profile, list the system's top 5 jobs.
3. Ask career personnel or faculty to mark each job *Relevant* or *Not relevant*.
4. Compute precision at 5:

```
Precision@5 = relevant jobs among the top 5 ÷ 5
```

5. Report the average across all profiles.

| Profile | Course | Top-5 relevant | Precision@5 |
|---|---|---|---|
| P1 | | /5 | |
| P2 | | /5 | |
| P3 | | /5 | |
| **Average** | | | |

Use the results to adjust weights and skill aliases, and report what changed.

## 6.5 Reporting the Results

For the paper, present: the test-case summary (6.2), the average SUS score and respondent comments (6.3), the Precision@5 table (6.4), and the limitations noted during testing.
