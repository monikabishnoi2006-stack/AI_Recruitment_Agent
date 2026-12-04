
import json
from llm_service import generate_response


class CandidateMatchingAgent:

    def match_candidate(self, job_data, candidate_data):

        required_skills = [
            skill.lower()
            for skill in job_data.get("required_skills", [])
        ]

        candidate_skills = [
            skill.lower()
            for skill in candidate_data.get("skills", [])
        ]

        matched_skills = [
            skill for skill in required_skills
            if skill in candidate_skills
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill not in candidate_skills
        ]

        total_skills = len(required_skills)

        if total_skills > 0:
            match_percentage = (
                len(matched_skills) / total_skills
            ) * 100
        else:
            match_percentage = 0

        # LLM-based candidate evaluation
        prompt = f"""
You are an AI Recruitment Matching Assistant.

Evaluate the candidate against the job requirements.

Job Role: {job_data.get("job_role", "Not specified")}
Required Skills: {required_skills}
Candidate Skills: {candidate_skills}
Candidate Experience: {candidate_data.get("experience", "Not specified")}
Required Experience: {job_data.get("experience_required", "Not specified")}
Candidate Education: {candidate_data.get("education", [])}
Required Education: {job_data.get("education", [])}

Already matched skills: {matched_skills}
Missing skills: {missing_skills}

Provide:
1. A brief explanation of the candidate's suitability.
2. Important strengths.
3. Areas where the candidate needs improvement.

Do not invent candidate qualifications or experience.
Do not make a final hiring decision.
Keep the response concise and professional.
"""

        llm_analysis = generate_response(prompt)

        return {
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "match_percentage": round(match_percentage, 2),
            "llm_analysis": llm_analysis
        }


if __name__ == "__main__":

    agent = CandidateMatchingAgent()

    job_data = {
        "job_role": "Python Developer",
        "required_skills": [
            "Python",
            "SQL",
            "Machine Learning",
            "Communication"
        ],
        "experience_required": "2 years",
        "education": ["Bachelor's degree"]
    }

    candidate_data = {
        "skills": [
            "Python",
            "SQL",
            "Machine Learning",
            "Data Analysis",
            "Communication"
        ],
        "experience": "2 years",
        "education": ["Bachelor's degree"]
    }

    result = agent.match_candidate(job_data, candidate_data)

    print("\n===== LLM CANDIDATE MATCHING REPORT =====")
    print(json.dumps(result, indent=4))
