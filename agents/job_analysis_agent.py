
import json
import re
from llm_service import generate_response


class JobAnalysisAgent:

    def analyze(self, job_description):

        prompt = f"""
You are an expert HR Job Analysis Assistant.

Analyze the following job description carefully.

Extract:
1. Job role
2. Required technical and soft skills
3. Educational qualifications
4. Required years of experience

Return ONLY valid JSON in this exact format:

{{
    "job_role": "Job title",
    "required_skills": ["Skill 1", "Skill 2"],
    "education": ["Qualification 1"],
    "experience_required": "2 years"
}}

If any information is not mentioned, use
"Not specified" or an empty list as appropriate.

Do not invent requirements.

JOB DESCRIPTION:
{job_description}
"""

        # Send job description to Qwen LLM
        response = generate_response(prompt)

        # Extract JSON from LLM response
        try:
            json_match = re.search(
                r'\{.*\}',
                response,
                re.DOTALL
            )

            if not json_match:
                raise ValueError("LLM did not return valid JSON.")

            job_data = json.loads(json_match.group())

            return {
                "job_role": job_data.get(
                    "job_role", "Not specified"
                ),
                "required_skills": job_data.get(
                    "required_skills", []
                ),
                "education": job_data.get(
                    "education", []
                ),
                "experience_required": job_data.get(
                    "experience_required", "Not specified"
                )
            }

        except (json.JSONDecodeError, ValueError) as error:
            raise ValueError(
                f"Job Analysis Agent could not process "
                f"the LLM response: {error}"
            )


# Test the agent
if __name__ == "__main__":

    agent = JobAnalysisAgent()

    sample_jd = """
    We are looking for a Python Developer.

    Candidate should have knowledge of Python,
    SQL, Machine Learning and communication skills.

    Bachelor's degree required with 2 years experience.
    """

    result = agent.analyze(sample_jd)

    print("\n===== LLM JOB ANALYSIS REPORT =====")

    print(json.dumps(result, indent=4))
