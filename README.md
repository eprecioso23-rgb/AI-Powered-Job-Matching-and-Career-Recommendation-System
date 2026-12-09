# AI-Powered Job Matching and Career Recommendation System for Graduating Students

**Capstone 1 · Agusan del Sur State University · College of Computing and Information Sciences**

| | |
|---|---|
| **Researchers** | [Researcher 1] · [Researcher 2] |
| **Course / Section** | IS 108 – System Analysis and Design |
| **Adviser** | [Name] |
| **Status** | Capstone 1 prototype |
| **Live demo** | [Streamlit app link after deployment] |

A Streamlit-based information system that organizes graduate profiles and public job-vacancy data, compares skills and qualifications with vacancy requirements, recommends relevant jobs, highlights skills gaps, and summarizes job-demand patterns in an interactive dashboard.

> This is a decision-support prototype built on public or authorized secondary data. It does not submit applications or make hiring decisions. Match scores show similarity, not hiring probability.

## Features

- Graduate profile (course, skills, preferred location and category)
- Job matching with a transparent, adjustable scoring formula
- Ranked job recommendations with a minimum-score filter
- Skills-gap summary for each job
- Dashboard charts: in-demand skills and vacancies by category
- CSV report download

## Quick start

```bash
git clone https://github.com/[username]/ai-job-matching-dashboard.git
cd ai-job-matching-dashboard
python -m venv venv
venv\Scripts\activate            # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`. It starts with the illustrative data in `data/sample/jobs_sample.csv`.

Run the tests:

```bash
pytest
```

## Documentation

| # | Document | What it covers |
|---|---|---|
| 1 | [Project Overview](docs/01-project-overview.md) | Background, problem, objectives, scope, significance |
| 2 | [Requirements](docs/02-requirements.md) | Actors, functional and non-functional requirements, use cases, feasibility |
| 3 | [System Design](docs/03-system-design.md) | IPO framework, architecture, data flow, database diagram, modules |
| 4 | [Data Dictionary](docs/04-data-dictionary.md) | Every field, data sources, cleaning rules |
| 5 | [Dashboard Guide](docs/05-dashboard-guide.md) | Matching method, page-by-page specification, KPI definitions |
| 6 | [Testing and Evaluation](docs/06-testing-and-evaluation.md) | Test cases, usability questionnaire, relevance evaluation |
| 7 | [User Manual](docs/07-user-manual.md) | How students and career staff use the dashboard |
| 8 | [Deployment and Maintenance](docs/08-deployment-and-maintenance.md) | Streamlit Cloud deployment, data updates, troubleshooting |
| 9 | [References](docs/09-references.md) | Sources and citations |

## Repository structure

```
├── README.md
├── app.py                  # Streamlit entry point
├── requirements.txt
├── src/
│   └── matching.py         # scoring, ranking, skills gap
├── tests/
│   └── test_matching.py
├── data/
│   ├── raw/                # original downloads (not committed)
│   ├── processed/          # cleaned data
│   └── sample/             # illustrative sample data
└── docs/                   # project documentation
```

## Data handling

Use public or authorized secondary data only. Do not commit student records or other personal data. Confirm the terms of use of any website, and obtain permission, before collecting its data in bulk.

## Limitations

- Recommendation quality depends on dataset coverage, freshness, and completeness.
- Public vacancy data may be incomplete or change after collection.
- Matching scores indicate similarity, not hiring probability.
- Outputs require human judgment.

## License

[MIT, or "For academic purposes only"]
