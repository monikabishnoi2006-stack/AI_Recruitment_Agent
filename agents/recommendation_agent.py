
from llm_service import generate_response


class RecommendationAgent:

    def generate_recommendation(self, matching_result):

        score = matching_result["match_percentage"]

        # Existing recommendation logic preserved
        if score >= 80:
            recommendation = "Strong Match"

        elif score >= 60:
            recommendation = "Moderate Match"

        else:
            recommendation = "Low Match"

        matched_skills = matching_result.get(
            "matched_skills", []
        )

        missing_skills = matching_result.get(
            "missing_skills", []
        )

        llm_analysis = matching_result.get(
            "llm_analysis", "Not available"
        )

        # LLM-based recommendation explanation
        prompt = f"""
You are an AI Recruitment Recommendation Assistant.

Analyse the candidate's matching results.

Match Score: {score}%
Match Category: {recommendation}
Matched Skills: {matched_skills}
Missing Skills: {missing_skills}

Candidate Evaluation:
{llm_analysis}

Generate a short professional recommendation for the recruiter.

Include:
1. Why this candidate received this recommendation.
2. Key strengths.
3. Any important concerns.

Do not invent candidate information.
Do not make an automatic final hiring decision.
Keep the explanation concise.
"""

        message = generate_response(prompt)

        return {
            "match_score": score,
            "recommendation": recommendation,
            "message": message,
            "final_decision": "Human recruiter review required"
        }


if __name__ == "__main__":

    agent = RecommendationAgent()

    sample_result = {
        "match_percentage": 100.0,
        "matched_skills": [
            "python",
            "sql",
            "machine learning",
            "communication"
        ],
        "missing_skills": [],
        "llm_analysis": (
            "Candidate has all required skills and "
            "meets the education and experience requirements."
        )
    }

    result = agent.generate_recommendation(sample_result)

    print("\n===== LLM CANDIDATE RECOMMENDATION =====")

    for key, value in result.items():
        print(f"{key}: {value}")
