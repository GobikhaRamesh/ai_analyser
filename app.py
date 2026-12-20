import streamlit as st
import pandas as pd
import io
import re

from resume_parser import extract_resume_text, extract_skills
from job_matcher import recommend_jobs
from roadmap_generator import generate_learning_roadmap

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from xml.sax.saxutils import escape


# ---------------------------------
# PDF REPORT GENERATION
# ---------------------------------

def create_pdf_report(skills, jobs, missing_skills, roadmap):

    buffer = io.BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    content = []

    content.append(
        Paragraph(
            "AI Resume Analyzer Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph("1. Extracted Skills", styles["Heading2"])
    )

    content.append(
        Paragraph(
            escape(", ".join(skills)) or "No skills found",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph("2. Recommended Jobs", styles["Heading2"])
    )

    for _, job in jobs.iterrows():

        job_name = job.get(
            "job_title",
            job.get("role", "Recommended Job")
        )

        content.append(
            Paragraph(
                escape(str(job_name)) + " - "
                + f"{job['match_percentage']:.2f}% match",
                styles["Normal"]
            )
        )

        content.append(Spacer(1, 8))

    content.append(Spacer(1, 10))

    content.append(
        Paragraph("3. Missing Skills", styles["Heading2"])
    )

    content.append(
        Paragraph(
            escape(", ".join(missing_skills))
            if missing_skills else "No missing skills found",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph("4. Personalized Learning Roadmap",
                  styles["Heading2"])
    )

    for item in roadmap:

        content.append(
            Paragraph(
                escape(item["skill"]) + ": "
                + escape(item["resource"]),
                styles["Normal"]
            )
        )

        content.append(Spacer(1, 8))

    pdf.build(content)

    buffer.seek(0)

    return buffer


# ---------------------------------
# MISSING SKILLS IDENTIFICATION
# ---------------------------------

def find_missing_skills(jobs, extracted_skills):

    known_skills = [
        "python", "java", "c", "c++",
        "javascript", "html", "css",
        "sql", "mysql", "machine learning",
        "deep learning", "data analysis",
        "pandas", "numpy", "tensorflow",
        "excel", "flask", "git", "github",
        "power bi", "communication",
        "problem solving"
    ]

    required_skills = set()

    for skill_text in jobs["required_skills"].fillna(""):

        skill_text = str(skill_text).lower()

        for skill in known_skills:

            pattern = (
                r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
            )

            if re.search(pattern, skill_text):
                required_skills.add(skill)

    missing_skills = sorted(
        required_skills - set(extracted_skills)
    )

    return missing_skills


# ---------------------------------
# STREAMLIT APPLICATION
# ---------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

st.write(
    "Welcome to AI Resume Analyzer!"
)

st.write(
    "Upload your resume to analyze your skills "
    "and find suitable jobs."
)

st.divider()


# ---------------------------------
# RESUME UPLOAD
# ---------------------------------

uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["pdf", "docx"]
)


if uploaded_file is not None:

    try:

        # Extract resume text
        resume_text = extract_resume_text(uploaded_file)

        if not resume_text.strip():

            st.error("Could not extract text from this resume.")

        else:

            st.success("Resume uploaded successfully!")

            # Extract skills
            skills = extract_skills(resume_text)

            st.subheader("Extracted Skills")

            if skills:
                st.write(", ".join(skills))
            else:
                st.warning("No matching skills found.")

            # ---------------------------------
            # JOB RECOMMENDATIONS
            # ---------------------------------

            st.subheader("Recommended Jobs")

            recommended_jobs = recommend_jobs(skills)

            if recommended_jobs.empty:

                st.warning("No suitable jobs found.")

            else:

                st.dataframe(
                    recommended_jobs,
                    use_container_width=True
                )

                # ---------------------------------
                # MISSING SKILLS
                # ---------------------------------

                missing_skills = find_missing_skills(
                    recommended_jobs,
                    skills
                )

                st.subheader("Missing Skills")

                if missing_skills:

                    st.write(", ".join(missing_skills))

                    # ---------------------------------
                    # LEARNING ROADMAP
                    # ---------------------------------

                    st.subheader("Personalized Learning Roadmap")

                    roadmap = generate_learning_roadmap(
                        missing_skills
                    )

                    st.table(
                        pd.DataFrame(roadmap)
                    )

                else:

                    st.success("No missing skills found!")

                    roadmap = []

                # ---------------------------------
                # PDF REPORT DOWNLOAD
                # ---------------------------------

                st.divider()

                st.subheader("Download Your Report")

                pdf_file = create_pdf_report(
                    skills,
                    recommended_jobs,
                    missing_skills,
                    roadmap
                )

                st.download_button(
                    label="📥 Download PDF Report",
                    data=pdf_file,
                    file_name="Resume_Analysis_Report.pdf",
                    mime="application/pdf"
                )

    except Exception as e:

        st.error(f"An error occurred: {e}")

else:

    st.info("Please upload your resume to start analysis.")