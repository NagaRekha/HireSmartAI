from datetime import datetime
from services.experience_calculator import parse_date


def calculate_career_gap(companies):

    if len(companies) <= 1:
        return {
            "total_gap_months": 0,
            "gaps": []
        }

    # Sort by start date
    companies = sorted(
        companies,
        key=lambda x: parse_date(x["start_date"])
    )

    gaps = []
    total_gap = 0

    for i in range(len(companies) - 1):

        current = companies[i]
        next_company = companies[i + 1]

        end = parse_date(current["end_date"])
        start = parse_date(next_company["start_date"])

        months = (
            (start.year - end.year) * 12
            + (start.month - end.month)
        )

        if months > 0:
            gaps.append({
                "after_company": current["company"],
                "before_company": next_company["company"],
                "gap_months": months
            })

            total_gap += months

    return {
        "total_gap_months": total_gap,
        "gaps": gaps
    }