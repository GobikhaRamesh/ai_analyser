def generate_learning_roadmap(missing_skills):

    learning_resources = {
        "python": "Python Basics - W3Schools",
        "java": "Java Programming - GeeksforGeeks",
        "sql": "SQL Tutorial - W3Schools",
        "machine learning": "Machine Learning - Kaggle",
        "deep learning": "Deep Learning - Coursera",
        "pandas": "Pandas Tutorial - Kaggle",
        "numpy": "NumPy Tutorial - W3Schools",
        "tensorflow": "TensorFlow Tutorials",
        "html": "HTML Tutorial - W3Schools",
        "css": "CSS Tutorial - W3Schools",
        "javascript": "JavaScript Tutorial - W3Schools",
        "flask": "Flask Tutorial - Official Documentation",
        "git": "Git Tutorial - GitHub",
        "github": "GitHub Skills"
    }

    roadmap = []

    for skill in missing_skills:

        resource = learning_resources.get(
            skill.lower(),
            "Search for " + skill + " beginner tutorials"
        )

        roadmap.append({
            "skill": skill,
            "resource": resource
        })

    return roadmap