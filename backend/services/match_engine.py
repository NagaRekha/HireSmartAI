from services.skill_dictionary import SKILL_DICTIONARY


def normalize_skills(skills):

    normalized = set()

    for skill in skills:

        skill_lower = skill.lower().strip()

        matched = False

        for master_skill, aliases in SKILL_DICTIONARY.items():

            if skill_lower == master_skill.lower():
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

    IGNORE_SKILLS = {
        "windows",
        "linux",
        "ms office",
        "communication",
        "leadership",
        "team player",
        "hardworking",
        "problem solving"
    }

    strong_skills = []

    for skill in resume_skills:
        if skill.lower() not in IGNORE_SKILLS:
            strong_skills.append(skill)

    resume_normalized = normalize_skills(strong_skills)
    jd_normalized = normalize_skills(jd_skills)

    matched = sorted(list(resume_normalized & jd_normalized))
    missing = sorted(list(jd_normalized - resume_normalized))
    IGNORE_MISSING = {
        "communication",
        "analytical skills",
        "problem-solving skills",
        "leadership",
        "team player"
    }

    missing = [
    skill for skill in missing
    if skill.lower() not in IGNORE_MISSING
    ]

    if len(jd_normalized) == 0:
        percentage = 0
    else:
        percentage = round((len(matched) / len(jd_normalized)) * 100)

    return {

        "candidate_strong_skills": sorted(strong_skills)[:15],

        "jd_skills_found": matched,

        "critical_skills_missing": missing,

        "match_percentage": percentage,

        "match_count": len(matched),

        "required_count": len(jd_normalized)

    }