# 1. Project Overview

## 1.1 Background of the Study

The Philippine Statistics Authority (PSA) reported a 4.2% unemployment rate and an 11.9% underemployment rate in the Philippines for 2025. These figures describe the overall labor market, not graduate-specific outcomes.

Job information is available to jobseekers, for example through the PhilJobNet portal, where vacancies can be searched by position, employer, location, education level, and course. However, graduating students may still need help translating their qualifications into suitable job options and identifying skills to strengthen.

**Proposed response:** develop a Streamlit-based system that organizes graduate profiles and public job data, compares skills and qualifications, recommends relevant vacancies, and summarizes labor-market patterns.

## 1.2 Statement of the Problem

**General problem:** Graduating students may find it difficult to identify job opportunities aligned with their skills, qualifications, and career interests when information is not systematically matched.

**Specific research questions**

1. What graduate profile and job-vacancy data are needed for meaningful job matching?
2. How can student skills and qualifications be compared with employer requirements?
3. What system features are needed to recommend relevant jobs and highlight skills gaps?
4. How can job-demand and matching results be summarized through a Streamlit dashboard?
5. How can the proposed system be evaluated in terms of functionality, usability, and matching relevance?

## 1.3 Objectives

**General objective:** To design and develop a Streamlit-based AI-powered job matching and career recommendation information system for graduating students using secondary data.

**Specific objectives**

1. Identify and organize relevant secondary datasets on job vacancies, occupations, skills, and qualifications.
2. Design a graduate-profile and job-vacancy data structure suitable for matching.
3. Develop a job-matching method that compares profile skills and qualifications with vacancy requirements.
4. Provide career recommendations and skills-gap summaries based on matching results.
5. Build a Streamlit dashboard and evaluate the prototype for functionality, usability, and relevance.

## 1.4 Alignment of Questions, Objectives, and Outputs

| Research question | Objective | System output | Document |
|---|---|---|---|
| 1 | 1, 2 | Job and profile data structure | [Data Dictionary](04-data-dictionary.md) |
| 2 | 3 | Matching engine (`src/matching.py`) | [Dashboard Guide](05-dashboard-guide.md) |
| 3 | 4 | Recommendations and skills-gap page | [Requirements](02-requirements.md) |
| 4 | 5 | Streamlit dashboard (`app.py`) | [Dashboard Guide](05-dashboard-guide.md) |
| 5 | 5 | Test cases, questionnaire, relevance check | [Testing and Evaluation](06-testing-and-evaluation.md) |

## 1.5 Scope and Limitations

**Scope**

- Target users: graduating students, career personnel, and the system administrator.
- Uses public or authorized secondary job and labor-market data.
- Matches profile skills and qualifications with vacancy requirements.
- Displays ranked suggestions, skills gaps, filters, charts, and reports.
- Implemented as a Python and Streamlit prototype.

**Limitations**

- Recommendation quality depends on dataset coverage, freshness, and completeness.
- Public vacancy data may be incomplete or change after collection.
- Matching scores indicate similarity, not hiring probability.
- The prototype does not submit applications or make hiring decisions.
- It avoids sensitive personal data, and outputs require human judgment.

A future deployment would require an agreed client, data governance rules, regular dataset updates, and user validation.

## 1.6 Significance of the Study

| Beneficiary | Value |
|---|---|
| Graduating students | A clearer view of relevant job options and skills they may need to strengthen |
| Career services | Aggregated insight into job categories, skill demand, and common profile gaps |
| University | Evidence-informed support for career guidance and curriculum-to-market discussions |
| IS research | Demonstrates how data integration, skills-based matching, recommendation logic, and interactive analytics can support career decision-making |
