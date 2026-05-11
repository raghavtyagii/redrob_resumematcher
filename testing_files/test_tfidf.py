
from data import RESUMES
from normalizer import normalize_skills
from tfidf import build_tfidf_vector


candidate = "Arjun Sharma"

raw_skills = RESUMES[candidate]["skills"]

normalized_skills = normalize_skills(raw_skills)

vector = build_tfidf_vector(normalized_skills)

print(candidate)
print()
print(normalized_skills)
print()
print(vector)
print()
print("Vector Length:", len(vector))