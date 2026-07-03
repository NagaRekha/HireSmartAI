from datetime import datetime


def parse_date(date_string):

    date_string = date_string.strip()

    if date_string.lower() in ["present", "till now", "current"]:
        return datetime.today()

    # Normalize common month names
    replacements = {
        "Sept": "Sep",
        "September": "Sep",
        "January": "Jan",
        "February": "Feb",
        "March": "Mar",
        "April": "Apr",
        "June": "Jun",
        "July": "Jul",
        "August": "Aug",
        "October": "Oct",
        "November": "Nov",
        "December": "Dec"
    }

    for old, new in replacements.items():
        date_string = date_string.replace(old, new)

    formats = [
        "%b, %Y",
        "%b %Y",
        "%m/%Y",
        "%Y-%m"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            pass

    raise ValueError(f"Unsupported date format: {date_string}")


def calculate_experience(companies):

    total_months = 0
    company_experience = []

    for company in companies:

        start = parse_date(company["start_date"])
        end = parse_date(company["end_date"])

        months = (end.year - start.year) * 12 + (end.month - start.month)

        total_months += months

        company_experience.append({
            "company": company["company"],
            "designation": company["designation"],
            "experience_months": months
        })

    years = total_months // 12
    months = total_months % 12

    return {
        "total_experience": f"{years} Years {months} Months",
        "companies": company_experience
    }