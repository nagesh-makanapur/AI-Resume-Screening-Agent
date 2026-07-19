import os
import pandas as pd
import streamlit as st

from services.resume_service import ResumeService
from utils.recommendation import RecommendationEngine

# -------------------------------------------------
# Streamlit Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="AI Resume Screening Agent",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screening Agent")
st.write("Upload a Job Description and one or more resumes to rank candidates.")

st.markdown("---")

# -------------------------------------------------
# Upload Section
# -------------------------------------------------

st.header("📄 Upload Job Description")

jd_file = st.file_uploader(
    "Choose Job Description (.txt)",
    type=["txt"]
)

st.header("📑 Upload Resume(s)")

resume_files = st.file_uploader(
    "Choose Resume PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

# -------------------------------------------------
# Analyze Button
# -------------------------------------------------

if st.button("🚀 Analyze Resumes"):

    if jd_file is None:
        st.error("Please upload a Job Description.")

    elif len(resume_files) == 0:
        st.error("Please upload at least one Resume.")

    else:

        # -----------------------------------------
        # Create Temp Folders
        # -----------------------------------------

        os.makedirs("temp/jd", exist_ok=True)
        os.makedirs("temp/resumes", exist_ok=True)

        # Clear old resumes
        for file in os.listdir("temp/resumes"):
            os.remove(os.path.join("temp/resumes", file))

        # Save JD
        jd_path = os.path.join("temp/jd", jd_file.name)

        with open(jd_path, "wb") as f:
            f.write(jd_file.getbuffer())

        # Save uploaded resumes
        for resume in resume_files:

            resume_path = os.path.join(
                "temp/resumes",
                resume.name
            )

            with open(resume_path, "wb") as f:
                f.write(resume.getbuffer())

        st.success("Files uploaded successfully!")

        # -----------------------------------------
        # Process Resumes
        # -----------------------------------------

        results = ResumeService.process_all_resumes(
            "temp/resumes",
            jd_path
        )

        # -----------------------------------------
        # Sort by Final Score
        # -----------------------------------------

        results = sorted(
            results,
            key=lambda x: x["final_score"],
            reverse=True
        )

        # -----------------------------------------
        # Candidate Ranking Table
        # -----------------------------------------

        st.markdown("---")

        st.header("🏆 Candidate Ranking")

        table = []

        for index, candidate in enumerate(results, start=1):

            table.append({
                "Rank": index,
                "Candidate": candidate["name"],
                "Final Score": f"{candidate['final_score']:.2f} %",
                "Skill Score": f"{candidate['skill_score']:.2f} %",
                "Email": candidate["email"]
            })

        df = pd.DataFrame(table)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        # -----------------------------------------
        # Candidate Details
        # -----------------------------------------

        st.header("📄 Candidate Details")

        for index, candidate in enumerate(results, start=1):

            with st.expander(f"🏆 Rank {index} - {candidate['name']}"):

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader("Basic Information")

                    st.write(f"**Name:** {candidate['name']}")
                    st.write(f"**Email:** {candidate['email']}")
                    st.write(f"**Phone:** {candidate['phone']}")
                    st.write(f"**Experience:** {candidate['experience']}")

                    st.write("**Education:**")

                    for edu in candidate["education"]:
                        st.write(f"• {edu}")

                with col2:

                    st.subheader("Scores")

                    score = float(candidate["final_score"])
                    skill_score = float(candidate["skill_score"])
                    semantic_score = float(candidate["semantic_score"])

                    st.metric(
                        "Final Score",
                        f"{score:.2f}%"
                    )

                    st.metric(
                        "Skill Score",
                        f"{skill_score:.2f}%"
                    )

                    st.metric(
                        "Semantic Score",
                        f"{semantic_score:.2f}%"
                    )

                    st.progress(
                        min(score / 100.0, 1.0)
                    )

                st.markdown("---")

                st.subheader("✅ Matched Skills")

                if candidate["matched_skills"]:
                    st.success(", ".join(candidate["matched_skills"]))
                else:
                    st.info("No matched skills found.")

                st.subheader("❌ Missing Skills")

                if candidate["missing_skills"]:
                    st.error(", ".join(candidate["missing_skills"]))
                else:
                    st.success("No missing skills.")

        # -----------------------------------------
        # Recommendation
        # -----------------------------------------

            recommendation = RecommendationEngine.generate(candidate)

            st.markdown("---")

            st.subheader("🤖 Recommendation")

            # Match Level
            if recommendation["title"] == "Excellent Match":
                st.success(f"{recommendation['stars']} {recommendation['title']}")
            elif recommendation["title"] == "Good Match":
                st.success(f"{recommendation['stars']} {recommendation['title']}")
            elif recommendation["title"] == "Average Match":
                st.warning(f"{recommendation['stars']} {recommendation['title']}")
            else:
                st.error(f"{recommendation['stars']} {recommendation['title']}")

            # Reasoning
            st.markdown("### 📋 Reasoning")

            for reason in recommendation["reasons"]:
                st.write(f"✅ {reason}")

            # Final Recommendation
            st.markdown("### 💡 Final Recommendation")

            st.info(recommendation["recommendation"])