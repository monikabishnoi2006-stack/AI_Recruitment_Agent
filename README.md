
# AI Recruitment & Candidate Screening Agent

An Agentic AI-based recruitment assistant that helps recruiters analyse job descriptions, screen resumes, match candidates with job requirements, and generate recommendations.

## Project Overview

This project demonstrates an Agentic AI workflow for intelligent candidate screening and shortlisting. It uses multiple specialised agents coordinated through a central orchestrator.

## Key Features

- **Job Analysis Agent:** Extracts required skills, education, and experience from job descriptions.
- **Resume Screening Agent:** Extracts candidate details, skills, experience, education, and email from resumes.
- **Candidate Matching Agent:** Compares candidate skills with job requirements and calculates a match percentage.
- **Recommendation Agent:** Generates a recommendation based on the matching score.
- **Streamlit Dashboard:** Provides an interactive interface to enter a job description and upload a text-based resume.
- **Human-in-the-loop:** Keeps the final recruitment decision with a human recruiter.

## Technology Stack

- Python
- Streamlit
- Ollama
- Qwen2.5:3b
- OpenAI-compatible Python client
- JSON
- Regular Expressions (Regex)

## Project Structure

```text
AI_Recruitment_Agent/
│
├── agents/
│   ├── job_analysis_agent.py
│   ├── resume_screening_agent.py
│   ├── candidate_matching_agent.py
│   └── recommendation_agent.py
│
├── outputs/
├── sample_resumes/
├── data/
├── tests/
│
├── app.py
├── assistant.py
├── llm_service.py
├── main.py
├── recruitment_orchestrator.py
├── test_all_resumes.py
├── test_multiple_jobs.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/monikabishnoi2006-stack/AI_Recruitment_Agent.git
cd AI_Recruitment_Agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

Install the required Python packages used by the project.

### 5. Start Ollama

Make sure Ollama is installed and the Qwen2.5:3b model is available locally.

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## How It Works

1. The recruiter enters a job description.
2. The Job Analysis Agent identifies job requirements.
3. The Resume Screening Agent extracts candidate information.
4. The Candidate Matching Agent calculates the skill match.
5. The Recommendation Agent generates a recommendation.
6. The dashboard displays the results for human recruiter review.

## Limitations

- The current prototype processes one job description and one text-based resume at a time.
- Resume upload currently supports `.txt` files.
- Skill verification uses a predefined skill list.
- The recommendation is decision support, not a final hiring decision.

## Future Scope

- Support for PDF and DOCX resumes.
- Multiple candidate processing and ranking.
- Database integration.
- Improved skill extraction and semantic matching.
- Advanced recruiter analytics.

## Team Members

- Akshara Saini – Project Lead & System Design
- Monika Khichar – AI / Agent Development
- Ashmi Sharma – Data & Candidate Screening
- Atashi Kashyap – Frontend, Testing & Evaluation

## Academic Project

Course: Agentic AI for Enterprise  
Institution: JK Lakshmipat University, Jaipur  
Faculty Mentor: Dr. Devisha Arunadevi Tiwari
## Dashboard Screenshots

### 1. Recruitment Overview
![Dashboard Overview](screenshots/dashboard-overview.png)

### 2. Candidate Ranking & Shortlisting
![Candidate Ranking](screenshots/candidate-ranking.png)

### 3. Top Candidates – Business Analyst
![Business Analyst](screenshots/top-candidates-business.png)

### 4. Top Candidates – Data Analyst
![Data Analyst](screenshots/top-candidates-data.png)

### 5. Top Candidates – Python Developer
![Python Developer](screenshots/top-candidates-python.png)

### 6. Candidate Screening Results
![Screening Results](screenshots/candidate-screening-results.png)

### 7. Candidate Match Score Comparison
![Match Score Chart](screenshots/match-score-chart.png)

### 8. Detailed Candidate Evaluation
![Candidate Evaluation](screenshots/candidate-evaluation.png)

### 9. AI Matching Analysis
![AI Matching Analysis](screenshots/ai-matching-analysis.png)

### 10. AI Recommendation
![AI Recommendation](screenshots/ai-recommendation.png)