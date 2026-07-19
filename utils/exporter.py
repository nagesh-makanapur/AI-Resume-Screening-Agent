import csv
import json
import os


class Exporter:

    @staticmethod
    def export_to_csv(results, filename="output/ranked_candidates.csv"):

        # Create output folder
        os.makedirs("output", exist_ok=True)

        filepath = os.path.join(filename)

        with open(filepath, "w", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Rank",
                "Name",
                "Email",
                "Phone",
                "Final Score",
                "Skill Score",
                "Semantic Score",
                "Education",
                "Experience",
                "Matched Skills",
                "Missing Skills"
            ])

            for rank, candidate in enumerate(results, start=1):

                writer.writerow([
                    rank,
                    candidate["name"],
                    candidate["email"],
                    candidate["phone"],
                    float(candidate["final_score"]),
                    float(candidate["skill_score"]),
                    float(candidate["semantic_score"]),
                    ", ".join(candidate["education"]),
                    candidate["experience"],
                    ", ".join(candidate["matched_skills"]),
                    ", ".join(candidate["missing_skills"])
                ])

        print(f"\n✅ CSV exported successfully: {filepath}")

        return filepath

    @staticmethod
    def export_to_json(results, filename="output/ranked_candidates.json"):

        # Create output folder
        os.makedirs("output", exist_ok=True)

        filepath = os.path.join(filename)

        json_results = []

        for rank, candidate in enumerate(results, start=1):

            json_results.append({

                "rank": rank,
                "name": candidate["name"],
                "email": candidate["email"],
                "phone": candidate["phone"],
                "final_score": float(candidate["final_score"]),
                "skill_score": float(candidate["skill_score"]),
                "semantic_score": float(candidate["semantic_score"]),
                "education": candidate["education"],
                "experience": candidate["experience"],
                "matched_skills": candidate["matched_skills"],
                "missing_skills": candidate["missing_skills"]

            })

        with open(filepath, "w", encoding="utf-8") as file:

            json.dump(
                json_results,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(f"\n✅ JSON exported successfully: {filepath}")

        return filepath