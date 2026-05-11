# normalizer.py

from data import SKILL_ALIASES


def normalize_skills(raw_skill_string):
    """
    Normalize a raw skill string into canonical skills.

    Steps:
    1. Split on commas
    2. Lowercase
    3. Strip whitespace
    4. Apply alias mapping
    5. Remove unknown skills
    6. Deduplicate
    7. Return sorted canonical skills
    """

    normalized_skills = []

    # Split skills using commas
    tokens = raw_skill_string.split(",")

    for token in tokens:

        # Lowercase + trim spaces
        token = token.lower().strip()

        # Keep only known aliases
        if token in SKILL_ALIASES:

            canonical_skill = SKILL_ALIASES[token]

            normalized_skills.append(canonical_skill)

    # Deduplicate using set
    deduplicated_skills = sorted(set(normalized_skills))

    return deduplicated_skills