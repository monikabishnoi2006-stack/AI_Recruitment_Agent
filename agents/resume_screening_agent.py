
import re
import json
from llm_service import generate_response


class ResumeScreeningAgent:

    def __init__(self):
        self.skills_list = [
            "python", "java", "sql", "mysql",
            "machine learning", "data analysis",
            "communication", "leadership",
            "excel", "power bi", "html",
            "css", "javascript"
        ]

    def extract_experience(self, resume_text):

        text = resume_text.lower()

        # Check whether candidate is a fresher
        fresher_patterns = [
            r'\bfresher\b',
            r'\bno\s+(?:full[- ]time\s+)?work\s+experience\b',
            r'\bno\s+professional\s+experience\b',
            r'\b0\s+years?\s+(?:of\s+)?experience\b'
        ]

        for pattern in fresher_patterns:
            if re.search(pattern, text):
                return "Fresher (0 years)"

        # Extract experience from resume text
        patterns = [
            r'(\d+(?:\.\d+)?)\s*\+?\s*years?\s+of\s+experience',
            r'experience\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*\+?\s*years?',
            r'(\d+(?:\.\d+)?)\s*\+?\s*years?\s+experience',
            r'(\d+)\s+months?\s+of\s+experience',
            r'worked\s+for\s+(\d+(?:\.\d+)?)\s+years?'
        ]

        for pattern in patterns:
            match = re.search(
                pattern,
                text,
                re.IGNORECASE
            )

            if match:
                value = match.group(1)

                if "month" in pattern:
                    return f"{value} months"

                return f"{value} years"

        return "Not specified"

    def screen_resume(self, resume_text):

        prompt = f"""
You are an expert AI Resume Screening Assistant.

Analyse the candidate's resume and extract:

1. Candidate name
2. Technical and soft skills
3. Educational qualifications

Return ONLY valid JSON in this exact format:

{{
    "candidate_name": "Candidate name",
    "skills": ["Python", "SQL"],
    "education": ["Bachelor's degree"]
}}

Rules:
- Extract only information supported by the resume.
- Do not invent skills or qualifications.
- If information is missing, use "Not specified".
- Return valid JSON only.

RESUME:
{resume_text}
"""

        response = generate_response(prompt)

        try:
            json_match = re.search(
                r'\{.*\}',
                response,
                re.DOTALL
            )

            if not json_match:
                raise ValueError(
                    "LLM did not return valid JSON."
                )

            candidate_data = json.loads(
                json_match.group()
            )

            # Verify skills directly from resume text
            resume_lower = resume_text.lower()

            verified_skills = [
                skill.title()
                for skill in self.skills_list
                if re.search(
                    r'(?<!\w)' + re.escape(skill) + r'(?!\w)',
                    resume_lower
                )
            ]

            # Combine skills and remove duplicates
            all_skills = []
            llm_skills = candidate_data.get("skills", [])

            if not isinstance(llm_skills, list):
                llm_skills = []

            for skill in llm_skills + verified_skills:

                if isinstance(skill, str):
                    clean_skill = skill.strip()

                    if clean_skill and clean_skill.lower() not in [
                        existing.lower()
                        for existing in all_skills
                    ]:
                        all_skills.append(clean_skill)

            # Extract email
            email_match = re.search(
                r'[\w.+-]+@[\w-]+\.[\w.-]+',
                resume_text
            )

            email = (
                email_match.group(0)
                if email_match else "Not provided"
            )

            # Extract experience directly from resume
            experience = self.extract_experience(
                resume_text
            )

            return {
                "candidate_name": candidate_data.get(
                    "candidate_name",
                    "Not specified"
                ),
                "skills": all_skills,
                "experience": experience,
                "education": candidate_data.get(
                    "education",
                    []
                ),
                "email": email
            }

        except (json.JSONDecodeError, ValueError) as error:

            raise ValueError(
                f"Resume Screening Agent could not process "
                f"the LLM response: {error}"
            )


if __name__ == "__main__":

    agent = ResumeScreeningAgent()

    sample_resume = """
    Rahul Sharma
    Email: rahul@gmail.com

    Python Developer

    Skills: Python, SQL, Machine Learning,
    Data Analysis and Communication.

    Bachelor's degree.
    2 years experience.
    """

    result = agent.screen_resume(sample_resume)

    print("\n===== LLM RESUME SCREENING REPORT =====")

    print(json.dumps(
        result,
        indent=4
    ))
