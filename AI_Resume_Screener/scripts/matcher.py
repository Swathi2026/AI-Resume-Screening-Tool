from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def match_score(resume_text, job_description):
    resume_emb = model.encode([resume_text])
    jd_emb = model.encode([job_description])
    return cosine_similarity(resume_emb, jd_emb)[0][0]
