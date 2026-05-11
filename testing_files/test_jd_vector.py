
from jd_vector import get_all_jd_vectors


jd_vectors = get_all_jd_vectors()

for jd_name, jd_data in jd_vectors.items():

    print(jd_name)
    print()

    print("Normalized Skills:")
    print(jd_data["skills"])
    print()

    print("Vector:")
    print(jd_data["vector"])
    print()

    print("Vector Length:", len(jd_data["vector"]))
    print()

    print("=" * 50)