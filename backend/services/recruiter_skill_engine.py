from services.skill_dictionary import SKILL_DICTIONARY


def normalize(skill):

    skill = skill.lower().strip()

    for master, aliases in SKILL_DICTIONARY.items():

        if skill == master.lower():
            return master

        for alias in aliases:

            if alias.lower() in skill or skill in alias.lower():
                return master

    return skill


def recruiter_skill_analysis(resume_skills, jd_skills):

    resume_normalized = {
        normalize(skill): skill
        for skill in resume_skills
    }

    candidate_strong_skills = sorted(
        list(resume_normalized.values())
    )

    matched = []

    missing = []

    related = []

    for jd_skill in jd_skills:

        normalized_jd = normalize(jd_skill)

        if normalized_jd in resume_normalized:

            matched.append({
                "jd_skill": jd_skill,
                "candidate_skill": resume_normalized[normalized_jd]
            })

        else:

            found_related = False

            for resume_skill in resume_skills:

                if normalized_jd in resume_skill.lower():

                    related.append({
                        "jd_skill": jd_skill,
                        "candidate_skill": resume_skill
                    })

                    found_related = True
                    break

            if not found_related:

                missing.append(jd_skill)

    percentage = 0

    if len(jd_skills):

        percentage = round(
            len(matched) / len(jd_skills) * 100
        )

    if percentage >= 85:

        recommendation = "Strong Match"

    elif percentage >= 70:

        recommendation = "Good Match"

    elif percentage >= 50:

        recommendation = "Average Match"

    else:

        recommendation = "Weak Match"

    return {

        "candidate_strong_skills": candidate_strong_skills,

        "jd_matched_skills": matched,

        "jd_missing_skills": missing,

        "related_skills": related,

        "match_percentage": percentage,

        "recommendation": recommendation
    }