import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS = [
    "python", "machine learning", "sql", "deep learning",
    "nlp", "data analysis", "tensorflow", "pandas", "scikit-learn"
]

def extract_skills(text):
    text = text.lower()
    return [skill for skill in SKILLS if skill in text]
