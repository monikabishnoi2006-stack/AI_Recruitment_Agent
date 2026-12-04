
import os
import json
import csv

from agents.job_analysis_agent import JobAnalysisAgent
from agents.resume_screening_agent import ResumeScreeningAgent
from agents.candidate_matching_agent import CandidateMatchingAgent
from agents.recommendation_agent import RecommendationAgent


# Three sample job descriptions
JOB_DESCRIPTIONS = [
    """
    Job Title: Python Developer

    Required Skills: Python, SQL, Machine Learning,
    Data Analysis, Communication.

    Education: Bachelor's degree in Computer Science,
    IT or related field.

    Experience: 2 years.
    """,

    """
    Job Title: Data Analyst

    Required Skills: Excel, SQL, Power BI,
    Data Analysis, Communication.

    Education: Bachelor's degree in Statistics,
    Business or related field.

    Experience: 1 year.
    """,

    """
    Job Title: Business Analyst

    Required Skills: Excel, SQL, Power BI,
    Communication, Leadership.

    Education: Bachelor's degree in Business
    Administration or related field.

    Experience: 1 year.
    """
]


def main():

    job_agent = JobAnalysisAgent()
    resume_agent = ResumeScreeningAgent()
    matching_agent = CandidateMatchingAgent()
    recommendation_agent = RecommendationAgent()

    resume_folder = "sample_resumes"
    output_folder = "outputs"

    os.makedirs(output_folder, exist_ok=True)

    all_results = []

    # Read and screen all resumes once
    candidates = []

    print("\n========== SCREENING ALL CANDIDATES ==========\n")

    for filename in sorted(os.listdir(resume_folder)):

        if filename.lower().endswith(".txt"):

            filepath = os.path.join(resume_folder, filename)

            with open(filepath, "r", encoding="utf-8") as file:
                resume_text = file.read()

            candidate_data = resume_agent.screen_resume(resume_text)

            candidates.append({
                "filename": filename,
                "data": candidate_data
            })

            print("Screened:", candidate_data["candidate_name"])

    # Analyse each job and compare all candidates
    for job_number, job_description in enumerate(
        JOB_DESCRIPTIONS, start=1
    ):

        print(f"\n========== JOB {job_number} ANALYSIS ==========\n")

        job_data = job_agent.analyze(job_description)

        print("Job Role:", job_data["job_role"])
        print("Required Skills:", job_data["required_skills"])

        for candidate in candidates:

            candidate_data = candidate["data"]

            print("\n----------------------------------------")
            print("Job:", job_data["job_role"])
            print("Candidate:", candidate_data["candidate_name"])

            matching_result = matching_agent.match_candidate(
                job_data,
                candidate_data
            )

            recommendation = recommendation_agent.generate_recommendation(
                matching_result
            )

            result = {
                "job_role": job_data["job_role"],
                "candidate_name": candidate_data["candidate_name"],
                "match_percentage": matching_result["match_percentage"],
                "matched_skills": matching_result["matched_skills"],
                "missing_skills": matching_result["missing_skills"],
                "recommendation": recommendation,
                "llm_analysis": matching_result["llm_analysis"]
            }

            all_results.append(result)

            print("Match:", result["match_percentage"], "%")
            print("Matched Skills:", result["matched_skills"])
            print("Missing Skills:", result["missing_skills"])
            print("Recommendation:", recommendation)

    # Save complete JSON report
    json_path = os.path.join(
        output_folder, "multiple_job_evaluation.json"
    )

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(all_results, file, indent=4, ensure_ascii=False)

    # Save summary CSV report
    csv_path = os.path.join(
        output_folder, "multiple_job_evaluation.csv"
    )

    with open(csv_path, "w", newline="", encoding="utf-8") as file:

        fieldnames = [
            "job_role",
            "candidate_name",
            "match_percentage",
            "matched_skills",
            "missing_skills",
            "recommendation"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for result in all_results:

            writer.writerow({
                "job_role": result["job_role"],
                "candidate_name": result["candidate_name"],
                "match_percentage": result["match_percentage"],
                "matched_skills": ", ".join(result["matched_skills"]),
                "missing_skills": ", ".join(result["missing_skills"]),
                "recommendation": json.dumps(result["recommendation"])
            })

    print("\n========== EVALUATION COMPLETED ==========")
    print("Total assessments:", len(all_results))
    print("JSON Report:", json_path)
    print("CSV Report:", csv_path)


if __name__ == "__main__":
    main()
