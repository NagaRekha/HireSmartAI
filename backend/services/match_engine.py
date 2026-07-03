from services.skill_dictionary import SKILL_DICTIONARY


def normalize_skills(skills):

    normalized = set()

    for skill in skills:

        skill_lower = skill.lower().strip()

        matched = False

        for master_skill, aliases in SKILL_DICTIONARY.items():

            if skill_lower == master_skill:
                normalized.add(master_skill)
                matched = True
                break

            for alias in aliases:
                if alias.lower() in skill_lower or skill_lower in alias.lower():
                    normalized.add(master_skill)
                    matched = True
                    break

            if matched:
                break

        if not matched:
            normalized.add(skill_lower)

    return normalized


def compare_skills(resume_skills, jd_skills):

    resume_normalized = normalize_skills(resume_skills)
    jd_normalized = normalize_skills(jd_skills)

    matched = sorted(list(resume_normalized & jd_normalized))
    missing = sorted(list(jd_normalized - resume_normalized))
    extra = sorted(list(resume_normalized - jd_normalized))

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "extra_skills": extra,
        "match_count": len(matched),
        "required_count": len(jd_normalized)
    }