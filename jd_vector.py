
from data import JOB_DESCRIPTIONS
from normalizer import normalize_skills
from vocabulary import build_vocabulary


VOCABULARY = build_vocabulary()


def build_jd_vector(normalized_skills):
    """
    Build binary vector for JD.

    1 -> skill exists
    0 -> skill absent
    """

    vector = []

    for skill in VOCABULARY:

        if skill in normalized_skills:
            vector.append(1)

        else:
            vector.append(0)

    return vector


def get_all_jd_vectors():
    """
    Generate binary vectors
    for all JDs.
    """

    jd_vectors = {}

    for jd_name, jd_data in JOB_DESCRIPTIONS.items():

        normalized_skills = normalize_skills(
            jd_data["skills"]
        )

        vector = build_jd_vector(normalized_skills)

        jd_vectors[jd_name] = {
            "company": jd_data["company"],
            "role": jd_data["role"],
            "skills": normalized_skills,
            "vector": vector
        }

    return jd_vectors