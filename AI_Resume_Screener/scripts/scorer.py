def score_candidate(skill_count, similarity_score):
    return round((skill_count * 0.4 + similarity_score * 0.6) * 100, 2)
