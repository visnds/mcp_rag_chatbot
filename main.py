from resume_optimizer.parser import parse_resume, parse_job_desc
from resume_optimizer.matcher import match_skills
from resume_optimizer.optimizer import optimize_resume
import os
from dotenv import load_dotenv

load_dotenv()

def main():
    resume_text = """
    Jane Smith
    jane.smith@example.com | 555-0199

    EXPERIENCE:
    - Developed backend services using Python and FastAPI.
    - Managed cloud infrastructure on AWS.
    - Containerized applications using Docker.
    - Implemented CI/CD pipelines for automated testing.

    SKILLS:
    Python, AWS, Docker, Git, SQL, PostgreSQL, FastAPI
    """

    jd_text = """
    Senior Software Engineer - Backend

    Requirements:
    - Expert in Python and Django.
    - Experience with AWS and Kubernetes.
    - Proficiency in SQL and database optimization.
    - Knowledge of Machine Learning and NLP is preferred.

    Responsibilities:
    - Architect and build scalable APIs.
    - Optimize database performance.
    - Lead containerization efforts using Kubernetes.
    - Collaborate with data scientists on Machine Learning features.
    """

    print("="*50)
    print("RESUME OPTIMIZER START")
    print("="*50)

    resume_data = parse_resume(resume_text)
    job_data = parse_job_desc(jd_text)

    print(f"Candidate Name: {resume_data['name']}")
    print(f"Extracted Resume Skills: {', '.join(resume_data['skills'])}")
    print(f"Extracted JD Required Skills: {', '.join(job_data['required_skills'])}")

    match_results = match_skills(resume_data, job_data)

    print(f"\nMatch Score: {match_results['match_score']}%")
    print(f"Matching: {', '.join(match_results['matching_skills'])}")
    print(f"Missing: {', '.join(match_results['missing_skills'])}")

    optimized_content = optimize_resume(resume_data, job_data)

    print("\n--- RESULT ---")
    print(optimized_content)
    print("\n" + "="*50)

if __name__ == "__main__":
    main()
