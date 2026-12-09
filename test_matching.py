import pandas as pd
from src.matching import parse_skills, score_job, rank_jobs, top_skills

PROFILE = {"course": "BS Information Systems", "skills": ["python", "excel"],
           "preferred_location": "Butuan City", "preferred_category": "Information Technology"}


def test_parse_skills_normalizes_and_dedupes():
    assert parse_skills("MS Excel; Python , python") == {"excel", "python"}


def test_full_match_scores_100():
    job = pd.Series({"required_skills": "python; excel", "preferred_course": "BS Information Systems",
                     "location": "Butuan City", "category": "Information Technology"})
    assert score_job(PROFILE, job)["match_score"] == 100.0


def test_missing_skills_reported():
    job = pd.Series({"required_skills": "python; sql", "preferred_course": "x",
                     "location": "x", "category": "x"})
    assert score_job(PROFILE, job)["missing_skills"] == ["sql"]


def test_ranking_is_sorted_descending():
    jobs = pd.read_csv("data/sample/jobs_sample.csv")
    scores = rank_jobs(PROFILE, jobs)["match_score"].tolist()
    assert scores == sorted(scores, reverse=True)


def test_empty_profile_does_not_crash():
    jobs = pd.read_csv("data/sample/jobs_sample.csv")
    empty = {"course": "", "skills": [], "preferred_location": "", "preferred_category": ""}
    assert (rank_jobs(empty, jobs)["match_score"] == 0).all()


def test_top_skills_counts():
    jobs = pd.read_csv("data/sample/jobs_sample.csv")
    assert top_skills(jobs, 1).iloc[0]["skill"] == "communication"
