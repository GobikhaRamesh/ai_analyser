import PyPDF2
from docx import Document
import re


def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    text = ""

    if file_name.endswith(".pdf"):

        reader = PyPDF2.PdfReader(uploaded_file)

        for page in reader.pages:
            text += page.extract_text() or ""

    elif file_name.endswith(".docx"):

        document = Document(uploaded_file)

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

    return text


def extract_skills(text):

    skills_list = [
        "python", "java", "c", "c++",
        "javascript", "html", "css",
        "sql", "mysql", "machine learning",
        "deep learning", "data analysis",
        "pandas", "numpy", "tensorflow",
        "excel", "flask", "git", "github",
        "power bi", "communication",
        "problem solving"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills_list:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills