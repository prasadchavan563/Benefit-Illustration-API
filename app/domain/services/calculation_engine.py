from app.domain.services.premium_utils import get_annual_premium

class CalculationEngine:

    def calculate(self, policy):

        annual_premium = get_annual_premium(
            policy.modal_premium,
            policy.premium_frequency
        )

        results = []
        total_paid = 0

        for year in range(1, policy.pt + 1):

            # Premium logic
            if year <= policy.ppt:
                premium = annual_premium
                total_paid += premium
            else:
                premium = 0

            # Example actuarial placeholders (replace with Excel)
            guaranteed_addition = annual_premium * 0.10 if year <= policy.ppt else 0
            bonus = total_paid * 0.05

            maturity_value = policy.sum_assured + bonus + guaranteed_addition

            results.append({
                "year": year,
                "premium_paid": premium,
                "total_paid": total_paid,
                "guaranteed_addition": guaranteed_addition,
                "bonus": bonus,
                "maturity_value": maturity_value
            })

        return results