import streamlit as st

from src.ai_engine import generate_career_roadmap

st.set_page_config(
    page_title="AI Career Roadmap Generator",
    page_icon="🎓",
    layout="centered",
)


def main():
    st.title("AI-Powered Career Roadmap Generator 🎓")
    st.write(
        "Get a personalized, step-by-step roadmap based on your experience, "
        "target role, and long-term goals."
    )
    st.markdown("---")

    with st.form("career_form"):
        name = st.text_input("Name (optional)")

        experience_level = st.selectbox(
            "Current experience level",
            [
                "High school / Pre-university",
                "Undergraduate student",
                "Bootcamp student",
                "Self-taught beginner",
                "Early-career professional (0–2 years)",
                "Mid-career switching fields",
                "Other",
            ],
        )

        target_role = st.text_input(
            "Target job role",
            placeholder="e.g. Data Scientist, Backend Engineer, ML Engineer, Cloud Engineer",
        )

        career_goal = st.text_area(
            "Describe your career goal and context",
            placeholder=(
                "Example: I want to break into data science from a non-CS background "
                "and get an entry-level role in 12–18 months."
            ),
            height=140,
        )

        submitted = st.form_submit_button("Generate Roadmap")

    if submitted:
        if not target_role.strip() or not career_goal.strip():
            st.warning("Please fill in at least the target role and career goal.")
            return

        with st.spinner("Generating your personalized roadmap..."):
            roadmap = generate_career_roadmap(
                name=name,
                experience_level=experience_level,
                target_role=target_role,
                career_goal=career_goal,
            )

        st.markdown("---")
        st.subheader("Your Career Roadmap")
        st.markdown(roadmap)

        
        st.markdown("### Download")
        st.download_button(
            label="Download Roadmap as .txt",
            data=roadmap,
            file_name="career_roadmap.txt",
            mime="text/plain",
        )


if __name__ == "__main__":
    main()
