import re


def extract_basic_details(text):
    result = {
        "candidate_name": "",
        "email": "",
        "phone": "",
        "location": ""
    }

    # Email
    email = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    if email:
        result["email"] = email.group()

    # Phone Number
    phone = re.search(
        r'(\+91[- ]?)?[6-9]\d{9}',
        text
    )

    if phone:
        result["phone"] = phone.group()

    # Candidate Name
    lines = text.split("\n")

    for line in lines[:5]:
        line = line.strip()

        if (
            line
            and "@" not in line
            and len(line.split()) <= 4
        ):
            result["candidate_name"] = line
            break

    return result