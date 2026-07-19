class ScoringEngine:

    @staticmethod
    def calculate_score(
        skill_score,
        education_score,
        experience_score,
        semantic_score
    ):

        final_score = (
            skill_score * 0.50 +
            education_score * 0.20 +
            experience_score * 0.10 +
            semantic_score * 0.20
        )

        return round(final_score, 2)