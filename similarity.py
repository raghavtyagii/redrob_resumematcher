
import math


def cosine_similarity(vector_a, vector_b):
    """
    Compute cosine similarity between two vectors.

    cosine(A, B) =
        (A · B) / (|A| * |B|)
    """

    # Dot product
    dot_product = sum(
        a * b
        for a, b in zip(vector_a, vector_b)
    )

    # Magnitude of A
    magnitude_a = math.sqrt(
        sum(a * a for a in vector_a)
    )

    # Magnitude of B
    magnitude_b = math.sqrt(
        sum(b * b for b in vector_b)
    )

    # Prevent division by zero
    if magnitude_a == 0 or magnitude_b == 0:
        return 0

    return dot_product / (magnitude_a * magnitude_b)