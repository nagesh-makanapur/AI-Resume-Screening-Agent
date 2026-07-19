class RecommendationEngine:

    @staticmethod
    def generate(candidate):

        score = candidate["final_score"]
        matched = candidate["matched_skills"]
        missing = candidate["missing_skills"]
        education = candidate["education"]
        experience = candidate["experience"]

        reasons = []

        # Skills
        reasons.append(
            f"Matched {len(matched)} required skill(s)"
        )

        # Education
        if education:
            reasons.append("Education requirement satisfied")
        else:
            reasons.append("Education information missing")

        # Experience
        if experience == "Not Mentioned":
            reasons.append("Experience not mentioned")
        else:
            reasons.append("Experience available")

        # Missing Skills
        if missing:
            reasons.append(
                "Missing Skills: " + ", ".join(missing)
            )

        # Recommendation based on score
        if score >= 85:
            stars = "⭐⭐⭐⭐⭐"
            title = "Excellent Match"
            recommendation = "Highly Recommended for Interview"

        elif score >= 70:
            stars = "⭐⭐⭐⭐"
            title = "Good Match"
            recommendation = "Proceed to Technical Interview"

        elif score >= 50:
            stars = "⭐⭐⭐"
            title = "Average Match"
            recommendation = "Consider for Screening Round"

        else:
            stars = "⭐"
            title = "Low Match"
            recommendation = "Not Recommended"

        return {
            "stars": stars,
            "title": title,
            "reasons": reasons,
            "recommendation": recommendation
        }