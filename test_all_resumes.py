
import os
import json
from agents.resume_screening_agent import ResumeScreeningAgent

def main():
    agent = ResumeScreeningAgent()

    folder = "sample_resumes"

    print("\n========== MULTIPLE RESUME SCREENING ==========\n")

    for filename in sorted(os.listdir(folder)):

        if filename.endswith(".txt"):
            filepath = os.path.join(folder, filename)

            with open(filepath, "r", encoding="utf-8") as file:
                resume_text = file.read()

            print(f"\nProcessing: {filename}")
            print("-" * 50)

            try:
                result = agent.screen_resume(resume_text)

                print(json.dumps(result, indent=4))

            except Exception as error:
                print(f"Error processing {filename}: {error}")

    print("\n========== ALL RESUMES PROCESSED ==========")


if __name__ == "__main__":
    main()
