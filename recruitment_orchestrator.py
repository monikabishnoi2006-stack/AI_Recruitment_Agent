import json
from agents.job_analysis_agent import JobAnalysisAgent
from agents.resume_screening_agent import ResumeScreeningAgent
from agents.candidate_matching_agent import CandidateMatchingAgent
from agents.recommendation_agent import RecommendationAgent


class RecruitmentOrchestrator:

    def __init__(self):
        self.job_agent = JobAnalysisAgent()
        self.resume_agent = ResumeScreeningAgent()
        self.matching_agent = CandidateMatchingAgent()
        self.recommendation_agent = RecommendationAgent()

    def run_recruitment(self, job_description, resume_text):

        # Agent 1: Analyse Job Description
        job_data = self.job_agent.analyze(job_description)

        # Agent 2: Screen Candidate Resume
        candidate_data = self.resume_agent.screen_resume(resume_text)

        # Agent 3: Match Candidate with Job
        matching_result = self.matching_agent.match_candidate(
            job_data, candidate_data
        )

        # Agent 4: Generate Recommendation
        recommendation = self.recommendation_agent.generate_recommendation(
            matching_result
        )

        # Final Recruitment Report
        return {
            "job_analysis": job_data,
            "candidate_screening": candidate_data,
            "candidate_matching": matching_result,
            "recommendation": recommendation
        }


if __name__ == "__main__":

    system = RecruitmentOrchestrator()

    print("=" * 55)
    print("       AI RECRUITMENT & CANDIDATE SCREENING")
    print("=" * 55)

    print("\nEnter Job Description (type END on a new line):")

    job_description = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        job_description.append(line)

    print("\nEnter Candidate Resume (type END on a new line):")

    resume_text = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        resume_text.append(line)

    result = system.run_recruitment(
        "\n".join(job_description),
        "\n".join(resume_text)
    )
    # Save recruitment report
    with open("outputs/recruitment_report.json", "w") as file:
        json.dump(result, file, indent=4)

    print("\nReport saved successfully!")

    print("\n" + "=" * 55)
    print("             FINAL RECRUITMENT REPORT")
    print("=" * 55)

    for section, data in result.items():

        print(f"\n--- {section.upper().replace('_', ' ')} ---")

        for key, value in data.items():
            print(f"{key}: {value}")

    print("\n" + "=" * 55)
    print("       RECRUITMENT ANALYSIS COMPLETED")
    print("=" * 55)
