def calculate_score(
    experience,
    skill_match,
    career_gap,
    jd
):

    # Skill Score (50 Marks)
    required = skill_match["required_count"]
    matched = skill_match["match_count"]

    if required == 0:
        skill_score = 50
    else:
        skill_score = round((matched / required) * 50)

    # Experience Score (30 Marks)
    total_exp = experience["total_experience"]
    years = int(total_exp.split()[0])

    jd_exp = jd.get("experience_required", "")

    experience_score = 30

    if "3" in jd_exp and years < 3:
        experience_score = 10

    elif "5" in jd_exp and years < 5:
        experience_score = 20

    # Career Gap Score (10 Marks)
    gap = career_gap["total_gap_months"]

    if gap == 0:
        gap_score = 10
    elif gap <= 6:
        gap_score = 8
    elif gap <= 12:
        gap_score = 5
    else:
        gap_score = 2

    # Education Score
    education_score = 10

    # Overall Score
    overall = (
        skill_score +
        experience_score +
        gap_score +
        education_score
    )

    # Recommendation
    if overall >= 85:
        recommendation = "Strong Match"
    elif overall >= 70:
        recommendation = "Good Match"
    elif overall >= 50:
        recommendation = "Average Match"
    else:
        recommendation = "Weak Match"

    # Reasons
    reasons = []

    if matched >= required * 0.8:
        reasons.append("Most mandatory skills are available.")
    else:
        reasons.append("Some mandatory skills are missing.")

    if years >= 5:
        reasons.append("Candidate has strong experience.")
    elif years >= 3:
        reasons.append("Candidate meets the experience requirement.")
    else:
        reasons.append("Candidate has limited experience.")

    if gap == 0:
        reasons.append("No career gap found.")
    elif gap <= 6:
        reasons.append("Career gap is within acceptable range.")
    else:
        reasons.append("Career gap needs recruiter review.")

    return {
        "overall_score": overall,
        "skill_score": skill_score,
        "experience_score": experience_score,
        "education_score": education_score,
        "career_gap_score": gap_score,
        "recommendation": {
            "status": recommendation,
            "action": (
                "Proceed with Technical Interview"
                 if overall >= 85 else
                 "Technical Screening Recommended"
                 if overall >= 70 else
                 "Review Before Shortlisting"
                 if overall >= 50 else
                 "Not Suitable for Current Requirement"
            )
        },
        "reasons": reasons
    }