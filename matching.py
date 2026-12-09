"""Matching engine: compares a graduate profile with job vacancies."""
import re
import pandas as pd

SKILL_ALIASES = {
    "ms excel": "excel",
    "microsoft excel": "excel",
    "communication skills": "communication",
    "data analytics": "data analysis",
}

DEFAULT_WEIGHTS = {"skills": 0.60, "course": 0.20, "location": 0.10, "category": 0.10}


def normalize_skill(skill: str) -> str:
    skill = re.sub(r"\s+", " ", str(skill).strip().lower())
    return SKILL_ALIASES.get(skill, skill)


def parse_skills(text) -> set:
    parts = re.split(r"[;,|]", str(text))
    return {normalize_skill(p) for p in parts if p.strip()}


def score_job(profile: dict, job: pd.Series, weights=DEFAULT_WEIGHTS) -> dict:
    required = parse_skills(job["required_skills"])
    have = {normalize_skill(s) for s in profile["skills"]}

    skills_score = len(required & have) / len(required) if required else 0.0
    courses = {c.strip().lower() for c in str(job["preferred_course"]).split(";")}
    course_score = 1.0 if profile["course"].strip().lower() in courses else 0.0
    location_score = 1.0 if profile["preferred_location"].strip().lower() == str(job["location"]).strip().lower() else 0.0
    category_score = 1.0 if profile["preferred_category"].strip().lower() == str(job["category"]).strip().lower() else 0.0

    total = (
        weights["skills"] * skills_score
        + weights["course"] * course_score
        + weights["location"] * location_score
        + weights["category"] * category_score
    )
    return {
        "match_score": round(total * 100, 1),
        "matched_skills": sorted(required & have),
        "missing_skills": sorted(required - have),
    }


def rank_jobs(profile: dict, jobs: pd.DataFrame, weights=DEFAULT_WEIGHTS) -> pd.DataFrame:
    results = jobs.apply(lambda row: pd.Series(score_job(profile, row, weights)), axis=1)
    ranked = pd.concat([jobs, results], axis=1)
    return ranked.sort_values("match_score", ascending=False).reset_index(drop=True)


def top_skills(jobs: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    counts = jobs["required_skills"].apply(parse_skills).explode().dropna().value_counts().head(n)
    return counts.rename_axis("skill").reset_index(name="vacancies")
