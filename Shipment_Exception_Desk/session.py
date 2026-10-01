# session.py

from collections import defaultdict


class TriageSession:

    def __init__(self):
        self.results = []

    def add_result(self, result: dict):
        """
        Add one processed exception to the daily session.
        """

        self.results.append(result)

    def get_results(self):
        """
        Return all processed exceptions.
        """

        return self.results

    def generate_daily_summary(self) -> dict:
        """
        Generate real aggregated metrics.
        """

        total_exceptions = len(self.results)

        # -------------------------------------------------
        # Total compensation
        # -------------------------------------------------

        total_compensation = sum(
            result["compensation"]["amount"]
            for result in self.results
        )

        # -------------------------------------------------
        # Escalation rate
        # -------------------------------------------------

        escalated_count = sum(
            1
            for result in self.results
            if result["escalated"]
        )

        if total_exceptions > 0:

            escalation_rate = (
                escalated_count
                / total_exceptions
                * 100
            )

        else:

            escalation_rate = 0.0

        # -------------------------------------------------
        # Compensation by category
        # -------------------------------------------------

        category_totals = defaultdict(float)

        for result in self.results:

            category = result["category"]

            amount = result["compensation"]["amount"]

            category_totals[category] += amount

        # -------------------------------------------------
        # Costliest category
        # -------------------------------------------------

        if category_totals:

            costliest_category = max(
                category_totals,
                key=category_totals.get
            )

        else:

            costliest_category = None

        return {
            "total_exceptions": total_exceptions,

            "total_compensation": round(
                total_compensation,
                2
            ),

            "escalated_count": escalated_count,

            "escalation_rate": round(
                escalation_rate,
                2
            ),

            "category_totals": {
                category: round(amount, 2)
                for category, amount
                in category_totals.items()
            },

            "costliest_category": costliest_category
        }