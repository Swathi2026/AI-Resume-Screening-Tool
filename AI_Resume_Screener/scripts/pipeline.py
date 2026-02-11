from scripts.resume_parser import extract_text_from_pdf
from scripts.skill_extractor import extract_skills
from scripts.matcher import match_score
from scripts.scorer import score_candidate


def process_resume(pdf_path, job_description):
    text = extract_text_from_pdf(pdf_path)
    skills = extract_skills(text)
    similarity = match_score(text, job_description)
    final_score = score_candidate(len(skills), similarity)

    return {
        "skills": skills,
        "similarity": similarity,
        "score": final_score
    }
