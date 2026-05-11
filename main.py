
from ranking import rank_candidates
from data import JOB_DESCRIPTIONS


results = rank_candidates()

for jd_name, top_candidates in results.items():

    jd_info = JOB_DESCRIPTIONS[jd_name]

    print(f"{jd_name} — {jd_info['company']} ({jd_info['role']})")

    for name, score in top_candidates:
        print(f"{name} ({score})")

    print()