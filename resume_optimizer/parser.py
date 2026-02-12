import spacy
import re
from typing import Dict, List
from resume_optimizer.constants import COMMON_SKILLS

# Load spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    nlp = None

def parse_resume(text: str) -> Dict:
    """
    Parses resume text to extract key information: name, contact, skills, and experience.
    """
    doc = nlp(text) if nlp else None

    # Extract Name
    name = "Unknown"
    if doc:
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                name = ent.text
                break
    else:
        lines = [l.strip() for l in text.split('\n') if l.strip()]
        if lines:
            name = lines[0]

    # Extract Contact Info
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    phone_pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'

    emails = re.findall(email_pattern, text)
    phones = re.findall(phone_pattern, text)

    # Extract Skills
    skills = []
    for skill in COMMON_SKILLS:
        if re.search(rf'\b{re.escape(skill)}\b', text, re.IGNORECASE):
            skills.append(skill)

    # Extract Experience bullets
    experience = []
    for line in text.split('\n'):
        clean_line = line.strip()
        if clean_line.startswith(('-', '*', '•', '➢')):
            experience.append(clean_line.lstrip('-*•➢ ').strip())

    return {
        "name": name,
        "contact": {
            "email": emails[0] if emails else "Not found",
            "phone": phones[0] if phones else "Not found"
        },
        "skills": skills,
        "experience": experience
    }

def parse_job_desc(text: str) -> Dict:
    """
    Parses job description to extract required skills and key responsibilities.
    """
    # Extract Skills using the same DB for consistency
    required_skills = []
    for skill in COMMON_SKILLS:
        if re.search(rf'\b{re.escape(skill)}\b', text, re.IGNORECASE):
            required_skills.append(skill)

    responsibilities = []
    for line in text.split('\n'):
        clean_line = line.strip()
        if clean_line.startswith(('-', '*', '•', '➢')):
            responsibilities.append(clean_line.lstrip('-*•➢ ').strip())

    return {
        "required_skills": required_skills,
        "responsibilities": responsibilities
    }
