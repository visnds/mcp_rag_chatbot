import os
from typing import Dict
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

def optimize_resume(resume_info: Dict, job_info: Dict, api_key: str = None) -> str:
    """
    Rewrites or augments resume sections to emphasize matching skills and terms from the JD.
    """

    prompt_template = """
    You are an expert career coach and professional resume writer.
    Your goal is to optimize a candidate's resume to match a specific job description.

    CANDIDATE CURRENT INFO:
    - Name: {name}
    - Current Skills: {skills}
    - Experience Bullets:
    {experience}

    JOB REQUIREMENTS:
    - Required Skills: {required_skills}
    - Key Responsibilities:
    {responsibilities}

    TASK:
    1. Rewrite the Experience Bullets to use terminology from the Key Responsibilities where appropriate.
    2. Ensure that Matching Skills are prominently featured.
    3. Suggest how the candidate might address Missing Skills if they have related experience.
    4. Maintain a professional, confident tone.
    5. Format the output clearly as a revised resume section.

    OPTIMIZED RESUME SECTIONS:
    """

    prompt = PromptTemplate.from_template(prompt_template)

    input_data = {
        "name": resume_info.get("name", "Unknown"),
        "skills": ", ".join(resume_info.get("skills", [])),
        "experience": "\n".join([f"- {e}" for e in resume_info.get("experience", [])]),
        "required_skills": ", ".join(job_info.get("required_skills", [])),
        "responsibilities": "\n".join([f"- {r}" for r in job_info.get("responsibilities", [])])
    }

    effective_api_key = api_key or os.getenv("OPENAI_API_KEY")

    if effective_api_key:
        try:
            llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0.2,
                openai_api_key=effective_api_key
            )
            chain = prompt | llm | StrOutputParser()
            return chain.invoke(input_data)
        except Exception as e:
            return f"Error during optimization: {str(e)}\n\nFallback to basic view:\n{input_data}"
    else:
        return _mock_optimization(resume_info, job_info)

def _mock_optimization(resume_info: Dict, job_info: Dict) -> str:
    """
    Provides a simplified, rule-based optimization for demonstration without LLM.
    """
    optimized = f"--- OPTIMIZED RESUME FOR {resume_info.get('name').upper()} (DEBUG MODE) ---\n\n"

    optimized += "SKILLS & COMPETENCIES (Aligned to JD):\n"
    all_skills = sorted(list(set(resume_info.get("skills", []) + job_info.get("required_skills", []))))
    optimized += ", ".join(all_skills) + "\n\n"

    optimized += "REVISED EXPERIENCE:\n"
    for exp in resume_info.get("experience", []):
        match_found = False
        for rs in job_info.get("required_skills", []):
            if rs.lower() in exp.lower():
                match_found = True
                break

        prefix = "[MATCHED]" if match_found else "[REFINED]"
        optimized += f"- {prefix} {exp}\n"

    optimized += "\nADVISORY:\n"
    missing = set(job_info.get("required_skills", [])) - set(resume_info.get("skills", []))
    if missing:
        optimized += f"- Consider adding experience related to: {', '.join(missing)}\n"

    optimized += "\n(Note: Provide an OPENAI_API_KEY for full AI-powered optimization.)"
    return optimized
