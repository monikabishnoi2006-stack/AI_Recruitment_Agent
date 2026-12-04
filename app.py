
import streamlit as st
import json
import pandas as pd
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Recruitment Agent",
    page_icon="🤖",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
REPORT_FILE = BASE_DIR / "outputs" / "multiple_job_evaluation.json"

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():

    if not REPORT_FILE.exists():
        return []

    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data if isinstance(data, list) else []


data = load_data()

# ---------------- HEADER ----------------

st.title("🤖 AI Recruitment & Candidate Screening Agent")

st.caption(
    "Agentic AI Approach for Intelligent Candidate Screening and Shortlisting"
)

st.divider()

if not data:
    st.error(
        "No evaluation data found. Please run test_multiple_jobs.py first."
    )
    st.stop()

# ---------------- PREPARE DATA ----------------

records = []

for item in data:

    recommendation = item.get("recommendation", {})

    if not isinstance(recommendation, dict):
        recommendation = {}

    try:
        score = float(item.get("match_percentage", 0))
    except (TypeError, ValueError):
        score = 0.0

    records.append({
        "Job Role": item.get("job_role", "Not specified"),
        "Candidate": item.get("candidate_name", "Not specified"),
        "Match Score": score,
        "Matched Skills": item.get("matched_skills", []),
        "Missing Skills": item.get("missing_skills", []),
        "Recommendation": recommendation.get(
            "recommendation", "Not specified"
        ),
        "AI Analysis": item.get(
            "llm_analysis", "No analysis available"
        ),
        "Recommendation Message": recommendation.get(
            "message", "No recommendation available"
        ),
        "Final Decision": recommendation.get(
            "final_decision",
            "Human recruiter review required"
        )
    })

df = pd.DataFrame(records)

# ---------------- CANDIDATE RANKING ----------------

# Rank candidates separately within each job role.
# Equal scores receive the same rank.

df["Rank"] = (
    df.groupby("Job Role")["Match Score"]
    .rank(method="min", ascending=False)
    .astype(int)
)

# Shortlisting priority based on match score.
# This is a review priority, not an automatic hiring decision.

def get_priority(score):

    if score >= 80:
        return "High Priority"
    elif score >= 60:
        return "Medium Priority"
    else:
        return "Further Review"


df["Shortlisting Priority"] = df["Match Score"].apply(
    get_priority
)

# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.header("🔍 Filters")

job_roles = ["All Job Roles"] + sorted(
    df["Job Role"].dropna().unique().tolist()
)

selected_role = st.sidebar.selectbox(
    "Select Job Role",
    job_roles
)

filtered_df = df.copy()

if selected_role != "All Job Roles":
    filtered_df = filtered_df[
        filtered_df["Job Role"] == selected_role
    ]

candidates = ["All Candidates"] + sorted(
    filtered_df["Candidate"].dropna().unique().tolist()
)

selected_candidate = st.sidebar.selectbox(
    "Select Candidate",
    candidates
)

if selected_candidate != "All Candidates":
    filtered_df = filtered_df[
        filtered_df["Candidate"] == selected_candidate
    ]

st.sidebar.divider()

st.sidebar.info(
    "This system provides AI-assisted screening and ranking. "
    "Final hiring decisions require human recruiter review."
)

# ---------------- DASHBOARD METRICS ----------------

st.subheader("📊 Recruitment Overview")

total = len(filtered_df)

average_score = (
    filtered_df["Match Score"].mean()
    if total else 0
)

strong = len(
    filtered_df[filtered_df["Match Score"] >= 80]
)

moderate = len(
    filtered_df[
        (filtered_df["Match Score"] >= 60) &
        (filtered_df["Match Score"] < 80)
    ]
)

low = len(
    filtered_df[filtered_df["Match Score"] < 60]
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Assessments", total)
col2.metric("Average Match Score", f"{average_score:.2f}%")
col3.metric("Strong Matches", strong)
col4.metric("Moderate / Low Matches", moderate + low)

st.divider()

# ---------------- CANDIDATE RANKING TABLE ----------------

st.subheader("🏆 Candidate Ranking & Shortlisting")

st.caption(
    "Candidates are ranked separately for each job role "
    "according to their skill match percentage."
)

ranking_df = filtered_df.sort_values(
    by=["Job Role", "Match Score", "Candidate"],
    ascending=[True, False, True]
).copy()

ranking_display = ranking_df[
    [
        "Job Role",
        "Rank",
        "Candidate",
        "Match Score",
        "Shortlisting Priority"
    ]
].copy()

ranking_display["Match Score"] = ranking_display[
    "Match Score"
].map(lambda x: f"{x:.1f}%")

st.dataframe(
    ranking_display,
    use_container_width=True,
    hide_index=True
)

st.info(
    "High Priority: 80% or above | "
    "Medium Priority: 60%–79.99% | "
    "Further Review: Below 60%. "
    "These categories guide recruiter review and do not "
    "automatically accept or reject candidates."
)

st.divider()

# ---------------- TOP 3 CANDIDATES PER JOB ROLE ----------------

st.subheader("🥇 Top 3 Candidates per Job Role")

st.caption(
    "Top candidates are selected separately for each job role "
    "based on their match scores."
)

# Apply job-role filter, but do not apply candidate filter
shortlist_source = df.copy()

if selected_role != "All Job Roles":
    shortlist_source = shortlist_source[
        shortlist_source["Job Role"] == selected_role
    ]

top_candidates = (
    shortlist_source
    .sort_values(
        by=["Job Role", "Match Score", "Candidate"],
        ascending=[True, False, True]
    )
    .groupby("Job Role")
    .head(3)
)

if not top_candidates.empty:

    for role in sorted(top_candidates["Job Role"].unique()):

        st.markdown(f"### 💼 {role}")

        role_top = top_candidates[
            top_candidates["Job Role"] == role
        ]

        for _, candidate in role_top.iterrows():

            with st.container(border=True):

                col1, col2, col3 = st.columns([2, 1, 1])

                with col1:
                    st.markdown(
                        f"**Rank #{candidate['Rank']} — "
                        f"{candidate['Candidate']}**"
                    )

                    st.caption(
                        candidate["Shortlisting Priority"]
                    )

                with col2:
                    st.metric(
                        "Match Score",
                        f"{candidate['Match Score']:.1f}%"
                    )

                with col3:
                    skills = candidate["Matched Skills"]

                    skill_count = (
                        len(skills)
                        if isinstance(skills, list)
                        else 0
                    )

                    st.metric("Matched Skills", skill_count)

                if isinstance(skills, list) and skills:
                    st.write("**Matched Skills:** " + ", ".join(skills))

else:
    st.info("No candidates available for shortlisting.")

st.divider()


# ---------------- CANDIDATE RESULTS ----------------

st.subheader("👥 Candidate Screening Results")

display_df = filtered_df[
    [
        "Job Role",
        "Rank",
        "Candidate",
        "Match Score",
        "Recommendation"
    ]
].copy()

display_df["Match Score"] = display_df["Match Score"].map(
    lambda x: f"{x:.1f}%"
)

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

# ---------------- CHART ----------------

st.subheader("📈 Candidate Match Score Comparison")

chart_df = filtered_df[
    ["Candidate", "Match Score"]
].copy()

if not chart_df.empty:
    st.bar_chart(
        chart_df.set_index("Candidate")
    )
else:
    st.info("No candidate data available for the chart.")

# ---------------- CANDIDATE DETAILS ----------------

st.divider()

st.subheader("🔎 Detailed Candidate Evaluation")

if not filtered_df.empty:

    detail_options = {}

    for index, row in filtered_df.iterrows():

        label = (
            f"{row['Candidate']} | "
            f"{row['Job Role']} | "
            f"Rank {row['Rank']}"
        )

        detail_options[label] = index

    selected_detail = st.selectbox(
        "Choose candidate to view detailed report",
        list(detail_options.keys()),
        key="detail_candidate"
    )

    selected_index = detail_options[selected_detail]

    candidate = filtered_df.loc[selected_index]

    st.markdown(f"### {candidate['Candidate']}")
    st.write(f"**Job Role:** {candidate['Job Role']}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Candidate Match Score",
        f"{candidate['Match Score']:.1f}%"
    )

    col2.metric(
        "Rank in Job Role",
        f"#{candidate['Rank']}"
    )

    col3.metric(
        "Shortlisting Priority",
        candidate["Shortlisting Priority"]
    )

    st.progress(
        min(max(candidate["Match Score"] / 100, 0), 1)
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### ✅ Matched Skills")

        if candidate["Matched Skills"]:
            for skill in candidate["Matched Skills"]:
                st.write(f"• {skill}")
        else:
            st.write("No matched skills found.")

    with col2:
        st.markdown("#### ❌ Missing Skills")

        if candidate["Missing Skills"]:
            for skill in candidate["Missing Skills"]:
                st.write(f"• {skill}")
        else:
            st.write("No missing skills.")

    st.markdown("#### 🏆 AI Recommendation")
    st.write(candidate["Recommendation"])

    st.markdown("#### 🧠 AI Matching Analysis")
    st.write(candidate["AI Analysis"])

    st.markdown("#### 📋 Recommendation Explanation")
    st.write(candidate["Recommendation Message"])

    st.warning(
        "Final Decision: " + str(candidate["Final Decision"])
    )

else:
    st.info("No candidates available for this filter.")

# ---------------- DOWNLOAD REPORT ----------------

st.divider()

st.subheader("📥 Download Evaluation Report")

download_df = filtered_df[
    [
        "Job Role",
        "Rank",
        "Candidate",
        "Match Score",
        "Matched Skills",
        "Missing Skills",
        "Recommendation",
        "Shortlisting Priority"
    ]
].copy()

download_df["Matched Skills"] = download_df[
    "Matched Skills"
].apply(
    lambda x: ", ".join(x) if isinstance(x, list) else str(x)
)

download_df["Missing Skills"] = download_df[
    "Missing Skills"
].apply(
    lambda x: ", ".join(x) if isinstance(x, list) else str(x)
)

csv_data = download_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download CSV Report",
    data=csv_data,
    file_name="recruitment_evaluation_report.csv",
    mime="text/csv"
)

st.caption(
    "AI Recruitment Agent | Human-in-the-loop recruitment system"
)
