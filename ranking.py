
from data import RESUMES
from normalizer import normalize_skills
from tfidf import build_tfidf_vector
from jd_vector import get_all_jd_vectors
from similarity import cosine_similarity


def rank_candidates():

    jd_vectors = get_all_jd_vectors()

    results = {}

    for jd_name, jd_data in jd_vectors.items():

        rankings = []

        jd_vector = jd_data["vector"]

        for candidate_name, candidate_data in RESUMES.items():

            normalized_skills = normalize_skills(
                candidate_data["skills"]
            )

            resume_vector = build_tfidf_vector(
                normalized_skills
            )

            score = cosine_similarity(
                resume_vector,
                jd_vector
            )

            rankings.append(
                (
                    candidate_name,
                    round(score, 2)
                )
            )

        # Sort:
        # 1. descending score
        # 2. alphabetical name
        rankings.sort(
            key=lambda x: (-x[1], x[0])
        )

        results[jd_name] = rankings[:3]

    return results