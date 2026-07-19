from services.resume_service import ResumeService
from utils.exporter import Exporter

results = ResumeService.process_all_resumes(
    "resumes",
    "jd/sample_jd.txt"
)

# Sort candidates by final score (Highest first)
results = sorted(
    results,
    key=lambda candidate: candidate["final_score"],
    reverse=True
)

Exporter.export_to_csv(results)
Exporter.export_to_json(results)

print("\n" + "=" * 70)
print("RANKED CANDIDATES")
print("=" * 70)

rank = 1

for candidate in results:

    print(f"\nRank #{rank}")

    print("Name :", candidate["name"])

    print("Email :", candidate["email"])

    print("Final Score :", candidate["final_score"], "%")

    rank += 1