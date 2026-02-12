import unittest
from resume_optimizer.parser import parse_resume, parse_job_desc
from resume_optimizer.matcher import match_skills

class TestResumeOptimizer(unittest.TestCase):
    def test_parse_resume(self):
        text = "John Doe\nEmail: john@example.com\nSkills: Python, AWS\n- Built things"
        res = parse_resume(text)
        self.assertEqual(res['name'], "John Doe")
        self.assertIn("john@example.com", res['contact']['email'])
        self.assertIn("Python", res['skills'])
        self.assertIn("AWS", res['skills'])
        self.assertIn("Built things", res['experience'])

    def test_match_skills(self):
        resume_info = {'skills': ['Python', 'AWS'], 'experience': []}
        job_info = {'required_skills': ['Python', 'Kubernetes'], 'responsibilities': []}
        match = match_skills(resume_info, job_info)
        self.assertIn('Python', match['matching_skills'])
        self.assertIn('Kubernetes', match['missing_skills'])
        self.assertEqual(match['match_score'], 50.0)

if __name__ == '__main__':
    unittest.main()
