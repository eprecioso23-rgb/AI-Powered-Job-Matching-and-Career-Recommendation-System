"""Streamlit entry point: AI-Powered Job Matching and Career Recommendation System."""
import pandas as pd
import plotly.express as px
import streamlit as st

from src.matching import rank_jobs, top_skills

st.set_page_config(page_title="AI Job Matching Dashboard", layout="wide")

DISCLAIMER = ("Match scores show similarity between your profile and vacancy requirements. "
              "They are not a prediction of hiring outcomes.")


@st.cache_data
def load_jobs(path="data/sample/jobs_sample.csv"):
    return pd.read_csv(path)


jobs = load_jobs()
page = st.sidebar.radio("Navigation", ["Dashboard", "My Profile", "Find Jobs", "Skills Gap", "Reports"])

if "profile" not in st.session_state:
    st.session_state.profile = {"course": "", "skills": [], "preferred_location": "", "preferred_category": ""}
profile = st.session_state.profile

if page == "My Profile":
    st.title("My Profile")
    profile["course"] = st.text_input("Course", profile["course"])
    skills_text = st.text_input("Skills (comma-separated)", ", ".join(profile["skills"]))
    profile["skills"] = [s.strip() for s in skills_text.split(",") if s.strip()]
    locations = [""] + sorted(jobs["location"].unique())
    categories = [""] + sorted(jobs["category"].unique())
    profile["preferred_location"] = st.selectbox(
        "Preferred location", locations, index=locations.index(profile["preferred_location"]))
    profile["preferred_category"] = st.selectbox(
        "Preferred category", categories, index=categories.index(profile["preferred_category"]))
    filled = sum(bool(v) for v in profile.values())
    st.progress(filled / len(profile), text=f"Profile completeness: {filled / len(profile):.0%}")

else:
    ranked = rank_jobs(profile, jobs)
    threshold = st.sidebar.slider("Minimum match score", 0, 100, 50)
    recommended = ranked[ranked["match_score"] >= threshold]
    st.sidebar.caption(DISCLAIMER)

    if page == "Dashboard":
        st.title("Career Dashboard")
        c1, c2, c3 = st.columns(3)
        c1.metric("Vacancies loaded", len(jobs))
        c2.metric("Profile completeness", f"{sum(bool(v) for v in profile.values()) / len(profile):.0%}")
        c3.metric("Recommended matches", len(recommended))

        left, right = st.columns(2)
        left.subheader("In-demand skills")
        left.plotly_chart(px.bar(top_skills(jobs), x="vacancies", y="skill", orientation="h"), use_container_width=True)
        right.subheader("Vacancies by category")
        by_cat = jobs["category"].value_counts().rename_axis("category").reset_index(name="vacancies")
        right.plotly_chart(px.bar(by_cat, x="category", y="vacancies"), use_container_width=True)

        st.subheader("Recommended jobs")
        st.dataframe(recommended[["title", "employer", "location", "match_score"]].head(10), use_container_width=True)

    elif page == "Find Jobs":
        st.title("Find Jobs")
        cat = st.multiselect("Category", sorted(jobs["category"].unique()))
        view = recommended if not cat else recommended[recommended["category"].isin(cat)]
        st.dataframe(view[["title", "employer", "location", "category", "match_score"]], use_container_width=True)

    elif page == "Skills Gap":
        st.title("Skills Gap")
        labels = ranked["title"] + " – " + ranked["employer"]
        choice = st.selectbox("Choose a job", labels)
        row = ranked[labels == choice].iloc[0]
        st.metric("Match score", f"{row['match_score']}%")
        st.write("**Skills you have:**", ", ".join(row["matched_skills"]) or "None yet")
        st.write("**Skills to strengthen:**", ", ".join(row["missing_skills"]) or "None")

    elif page == "Reports":
        st.title("Reports")
        export = recommended[["title", "employer", "location", "match_score", "missing_skills"]].copy()
        export["missing_skills"] = export["missing_skills"].apply("; ".join)
        st.dataframe(export, use_container_width=True)
        st.download_button("Download matches (CSV)", export.to_csv(index=False), "job_matches.csv", "text/csv")
