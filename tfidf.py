# tfidf.py

import math

from data import RESUMES
from normalizer import normalize_skills
from vocabulary import build_vocabulary


VOCABULARY = build_vocabulary()


def compute_document_frequency():
    """
    Compute document frequency for each skill.
    
    df(skill) = number of resumes containing skill
    """

    df = {}

    for skill in VOCABULARY:
        df[skill] = 0

    for candidate_data in RESUMES.values():

        normalized_skills = normalize_skills(
            candidate_data["skills"]
        )

        for skill in normalized_skills:
            df[skill] += 1

    return df


def compute_idf():
    """
    Compute IDF using:

    IDF(skill) = ln(10 / df(skill))
    """

    total_resumes = len(RESUMES)

    df = compute_document_frequency()

    idf = {}

    for skill, frequency in df.items():

        idf[skill] = math.log(
            total_resumes / frequency
        )

    return idf


def compute_tf(normalized_skills):
    """
    Since skills are deduplicated:

    TF = 1 / total_unique_skills
    """

    total_skills = len(normalized_skills)

    tf = {}

    for skill in normalized_skills:
        tf[skill] = 1 / total_skills

    return tf


def build_tfidf_vector(normalized_skills):
    """
    Build TF-IDF vector aligned with vocabulary.
    """

    tf = compute_tf(normalized_skills)

    idf = compute_idf()

    vector = []

    for skill in VOCABULARY:

        tf_value = tf.get(skill, 0)

        tfidf = tf_value * idf[skill]

        vector.append(tfidf)

    return vector