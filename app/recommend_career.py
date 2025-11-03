import pandas as pd

def recommend_career(interest, skills):
    skills = [s.strip().lower() for s in skills.split(",")]

    if any(s in skills for s in ["ml", "machine learning", "data", "python"]):
        return "Data Science / AI-ML", [
            "Google Data Analytics Certificate",
            "IBM Machine Learning Professional Certificate",
            "DeepLearning.AI TensorFlow Developer"
        ]
    elif any(s in skills for s in ["html", "css", "javascript", "react"]):
        return "Web Development", [
            "Meta Front-End Developer Certificate",
            "Full Stack Web Development Bootcamp",
            "React Advanced Course"
        ]
    elif any(s in skills for s in ["sql", "excel", "tableau", "analytics"]):
        return "Data Analytics", [
            "Google Data Analytics Professional Certificate",
            "Microsoft Power BI Analyst",
            "Advanced Excel for Business"
        ]
    elif any(s in skills for s in ["network", "security", "linux"]):
        return "Cybersecurity", [
            "CompTIA Security+ Certification",
            "Certified Ethical Hacker (CEH)",
            "Google Cybersecurity Certificate"
        ]
    else:
        return "Software Development", [
            "Python Backend Development",
            "C++ System Design",
            "Java Spring Boot Certification"
        ]
