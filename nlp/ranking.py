class RankingEngine:

    @staticmethod
    def rank(candidates):
        return sorted(
            candidates,
            key=lambda x: x["Final Score"],
            reverse=True
        )