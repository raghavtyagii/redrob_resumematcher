from data import RESUMES
from normalizer import normalize_skills


def build_vocabulary():
    """
    Build a shared vocabulary from all
    normalized resume skills.

    Returns:
        alphabetically sorted list of skills
    """

    vocabulary = set()

    for candidate_data in RESUMES.values():

        raw_skills = candidate_data["skills"]

        normalized_skills = normalize_skills(raw_skills)

        vocabulary.update(normalized_skills)

    return sorted(vocabulary)