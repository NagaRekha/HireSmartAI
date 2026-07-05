from datetime import datetime
from services.experience_calculator import parse_date


def calculate_relevant_experience(companies, jd_skills):

    total_months = 0

    jd_skills = [skill.lower() for skill in jd_skills]

    for company in companies:

        designation = company.get("designation", "").lower()

        matched = False

        for skill in jd_skills:

            if skill in designation:
                matched = True
                break

        if matched:

            start = parse_date(company["start_date"])
            end = parse_date(company["end_date"])

            months = (
                (end.year - start.year) * 12
                + (end.month - start.month)
            )

            total_months += months

    years = total_months // 12
    months = total_months % 12

    return {
        "relevant_experience": f"{years} Years {months} Months",
        "relevant_months": total_months
    }