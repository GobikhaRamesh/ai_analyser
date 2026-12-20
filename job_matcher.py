import pandas as pd
import re


def recommend_jobs(resume_skills):

    file_path = "data/job_roles.csv"
    jobs = pd.read_csv(file_path)

    resume_skills = set(skill.lower() for skill in resume_skills)

    scores = []

    for _, job in jobs.iterrows():

        required = str(job["required_skills"]).lower()
        description = str(job["description"]).lower()

        job_text = required + " " + description

        matched = [
            skill for skill in resume_skills
            if re.search(r"(?<!\w)" + re.escape(skill) + r"(?!\w)", job_text)
        ]

        total = len(resume_skills)

        percentage = (
            len(matched) / total * 100 if total else 0
        )

        scores.append(percentage)

    jobs["match_percentage"] = scores

    jobs = jobs.sort_values(
        by="match_percentage",
        ascending=False
    )

    return jobs.head(3)