from typing import Dict, List, Set

def match_skills(resume_info: Dict, job_info: Dict) -> Dict:
    """
    Compares resume skills and experience to the JD requirements.
    """
    resume_skills = {s.lower() for s in resume_info.get("skills", [])}
    required_skills = {s.lower() for s in job_info.get("required_skills", [])}

    matching_skills = [s for s in job_info.get("required_skills", []) if s.lower() in resume_skills]
    missing_skills = [s for s in job_info.get("required_skills", []) if s.lower() not in resume_skills]

    experience_bullets = resume_info.get("experience", [])
    experience_text = " ".join(experience_bullets).lower()

    weak_points = []
    for resp in job_info.get("responsibilities", []):
        resp_lower = resp.lower()
        is_covered = False
        for skill in matching_skills:
            if skill.lower() in resp_lower and skill.lower() in experience_text:
                is_covered = True
                break

        if not is_covered:
            weak_points.append(resp)

    match_score = len(matching_skills) / len(required_skills) if required_skills else 1.0

    return {
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "weak_points": weak_points[:5],
        "match_score": round(match_score * 100, 2)
    }
