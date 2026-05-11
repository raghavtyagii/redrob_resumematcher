# Resume Matching Engine

A lightweight TF-IDF based resume matching engine built for the Redrob AI Campus Hackathon using Redrob AI.

## Features

- Skill normalization using canonical aliases
- Deduplication of resume skills
- Shared vocabulary construction
- Manual TF-IDF implementation
- Binary JD vector generation
- Cosine similarity ranking
- Deterministic top-3 candidate retrieval

## Tech Stack

- Python 3
- Standard library only

## Project Structure

```text
data.py
normalizer.py
vocabulary.py
tfidf.py
jd_vector.py
similarity.py
ranking.py
main.py
```

## Mathematical Methods

### TF

TF(skill, resume) = 1 / total_unique_skills

### IDF

IDF(skill) = ln(total_resumes / df(skill))

### Similarity

Cosine similarity between:
- resume TF-IDF vectors
- JD binary vectors

## How to Run

```bash
python main.py
```