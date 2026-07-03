def calculate_score(
    experience,
    skill_match,
    career_gap,
    jd
):

    # --------------------------
    # Skill Score (50 Marks)
    # --------------------------

    required = skill_match["required_count"]

    matched = skill_match["match_count"]

    if required == 0:
        skill_score = 50
    else:
        skill_score = round((matched / required) * 50)

    # --------------------------
    # Experience Score (30 Marks)
    # --------------------------

    total_exp = experience["total_experience"]

    years = int(total_exp.split()[0])

    jd_exp = jd.get("experience_required", "")

    experience_score = 30

    if "3" in jd_exp and years < 3:
        experience_score = 10

    elif "5" in jd_exp and years < 5:
        experience_score = 20

    # --------------------------
    # Career Gap (10 Marks)
    # --------------------------

    gap = career_gap["total_gap_months"]

    if gap == 0:
        gap_score = 10

    elif gap <= 6:
        gap_score = 8

    elif gap <= 12:
        gap_score = 5

    else:
        gap_score = 2

    # --------------------------
    # Education Score
    # --------------------------

    education_score = 10

    # --------------------------
    # Final Score
    # --------------------------

    overall = (
        skill_score +
        experience_score +
        gap_score +
        education_score
    )

    if overall >= 85:
        recommendation = "⭐⭐⭐⭐⭐ Strongly Recommended"

    elif overall >= 70:
        recommendation = "⭐⭐⭐⭐ Recommended"

    elif overall >= 50:
        recommendation = "⭐⭐⭐ Consider"

    else:
        recommendation = "⭐⭐ Not Recommended"

    return {

        "overall_score": overall,

        "skill_score": skill_score,

        "experience_score": experience_score,

        "education_score": education_score,

        "career_gap_score": gap_score,

        "recommendation": recommendation
    }