from pathlib import Path

import joblib
import pandas as pd
from django.conf import settings


DOMAINS = [
    "Artificial Intelligence",
    "Data Science",
    "Web Development",
    "Cyber Security",
    "Cloud Computing",
]

FEATURE_MAP = {
    "cgpa": "CGPA",
    "math_strength": "Math_Strength",
    "python": "Python",
    "dsa": "DSA",
    "machine_learning": "Machine_Learning",
    "sql": "SQL",
    "web_development": "Web_Development",
    "communication": "Communication",
    "leadership": "Leadership",
    "teamwork": "Teamwork",
    "presentation": "Presentation",
    "problem_solving": "Problem_Solving",
    "projects": "Projects",
    "certifications": "Certifications",
    "hackathons": "Hackathons",
    "internship_months": "Internship_Months",
}

SKILL_LABELS = {
    "math_strength": "Mathematics",
    "python": "Python",
    "dsa": "Data Structures",
    "machine_learning": "Machine Learning",
    "sql": "SQL",
    "web_development": "Web Development",
    "communication": "Communication",
    "leadership": "Leadership",
    "teamwork": "Teamwork",
    "presentation": "Presentation Skills",
    "problem_solving": "Problem Solving",
}

ROADMAPS = {
    "Artificial Intelligence": [
        ("Month 1", "Strengthen Python, statistics, and linear algebra foundations."),
        ("Month 2", "Build supervised and unsupervised ML projects with scikit-learn."),
        ("Month 3", "Learn deep learning basics and create one end-to-end AI project."),
        ("Month 4", "Study model deployment, APIs, and publish a portfolio case study."),
    ],
    "Data Science": [
        ("Month 1", "Practice Python, SQL, statistics, and exploratory data analysis."),
        ("Month 2", "Build dashboards and extract insights from real-world datasets."),
        ("Month 3", "Train predictive models and learn robust evaluation techniques."),
        ("Month 4", "Publish a data storytelling portfolio with two case studies."),
    ],
    "Web Development": [
        ("Month 1", "Strengthen HTML, CSS, JavaScript, and responsive UI fundamentals."),
        ("Month 2", "Build a Django application with authentication and a database."),
        ("Month 3", "Learn APIs, testing, deployment, and modern frontend patterns."),
        ("Month 4", "Ship a polished full-stack portfolio project."),
    ],
    "Cyber Security": [
        ("Month 1", "Study networking, Linux concepts, and security fundamentals."),
        ("Month 2", "Practice web security, authentication, and common vulnerabilities."),
        ("Month 3", "Complete hands-on labs and document security findings."),
        ("Month 4", "Prepare for an entry-level certification and publish a lab portfolio."),
    ],
    "Cloud Computing": [
        ("Month 1", "Learn cloud concepts, networking, and core infrastructure services."),
        ("Month 2", "Practice containers, storage, databases, and identity management."),
        ("Month 3", "Deploy a web application with monitoring and automation."),
        ("Month 4", "Prepare for a foundational cloud certification and document your build."),
    ],
}


def _artifact_path(filename):
    return Path(settings.BASE_DIR) / "ml_model" / filename


def predict_careers(data):
    model = joblib.load(_artifact_path("career_model.pkl"))
    encoders = joblib.load(_artifact_path("encoders.pkl"))
    row = {column: data[key] for key, column in FEATURE_MAP.items()}
    row["Interest"] = encoders["Interest"].transform([data["interest"]])[0]
    frame = pd.DataFrame([row])
    probabilities = model.predict_proba(frame)[0]
    domains = encoders["Career_Domain"].inverse_transform(model.classes_)
    scores = {domain: round(float(score) * 100, 1) for domain, score in zip(domains, probabilities)}
    return dict(sorted(scores.items(), key=lambda item: item[1], reverse=True))


def build_guidance(data, recommendation):
    ranked_skills = sorted(
        ((label, data[key]) for key, label in SKILL_LABELS.items()),
        key=lambda item: item[1],
        reverse=True,
    )
    strengths = [label for label, score in ranked_skills[:3]]
    weaknesses = [label for label, score in ranked_skills if score <= 6][:3]
    if len(weaknesses) < 3:
        weaknesses = [label for label, score in ranked_skills[-3:]]
    if data["projects"] < 3:
        weaknesses.append("Project Experience")
    return strengths, list(dict.fromkeys(weaknesses))[:4], ROADMAPS[recommendation]


def answer_career_question(question):
    text = question.lower()
    selected = next((domain for domain in DOMAINS if domain.lower() in text), None)
    aliases = {"ai engineer": "Artificial Intelligence", "data scientist": "Data Science"}
    selected = selected or next((domain for alias, domain in aliases.items() if alias in text), None)

    if selected:
        steps = " ".join(f"{month}: {task}" for month, task in ROADMAPS[selected])
        return f"For {selected}, focus on a steady four-month plan. {steps}"
    if "skill" in text or "improve" in text:
        return "Start with one target role, identify its top five skills, and build a small project every month. Use your SkillSync assessment report to prioritize the lowest-scoring skills first."
    if "intern" in text or "job" in text:
        return "Build a focused portfolio, document outcomes clearly, and tailor your resume to the role. Two polished projects with strong explanations are usually more valuable than many unfinished projects."
    if "hello" in text or "hi" in text:
        return "Hello. Ask me about a career domain, the skills required for a role, internships, or how to plan your learning roadmap."
    return "I can guide you on Artificial Intelligence, Data Science, Web Development, Cyber Security, and Cloud Computing. Ask about a domain or tell me which skills you want to strengthen."
