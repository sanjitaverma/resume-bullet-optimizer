import streamlit as st
from google import genai
from dotenv import load_dotenv
import os



load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def ask_gemini(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text


st.set_page_config(
    page_title="Resume Bullet Optimizer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Resume Bullet Optimizer")

st.write(
    "Transform weak resume bullets into recruiter-friendly, ATS-optimized achievements."
)



role = st.selectbox(
    "Target Role",
    [
        "Data Analyst",
        "Software Engineer",
        "Data Scientist",
        "Product Manager",
        "Business Analyst"
    ]
)



bullet = st.text_area(
    "Paste your resume bullet",
    height=180
)



if st.button("Optimize"):

    if bullet.strip() == "":
        st.warning("Please enter a resume bullet.")
        st.stop()

    try:

        with st.spinner("Optimizing resume bullet..."):

            

            optimized_bullet = ask_gemini(
                f"""
                You are an expert resume writer.

                Rewrite the following resume bullet
                for a {role} role.

                Requirements:
                - Strong action verbs
                - ATS-friendly wording
                - Professional tone
                - Quantify impact when possible
                - Return only the rewritten bullet

                Resume Bullet:
                {bullet}
                """
            )

           

            keywords = ask_gemini(
                f"""
                Extract ATS keywords from this bullet.

                {optimized_bullet}

                Return only a comma-separated list.
                """
            )

            

            score_text = ask_gemini(
                f"""
                Evaluate this resume bullet.

                {optimized_bullet}

                Give:

                Score: X/10

                Then explain briefly:
                - Strengths
                - Areas for improvement

                Keep response concise.
                """
            )

            

            metric_suggestions = ask_gemini(
                f"""
                Suggest 5 realistic impact metrics
                that could strengthen this resume bullet.

                {bullet}

                Return bullet points only.
                """
            )

       

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Original Bullet")
            st.info(bullet)

        with col2:
            st.subheader("Optimized Bullet")
            st.success(optimized_bullet)

        st.divider()

        st.subheader("📈 Resume Strength Score")
        st.write(score_text)

        st.divider()

        st.subheader("🔑 ATS Keywords")
        st.write(keywords)

        st.divider()

        st.subheader("📊 Suggested Impact Metrics")
        st.write(metric_suggestions)

        st.divider()

        st.success("Optimization Complete ✅")

    except Exception as e:
        st.error(f"Error: {e}")