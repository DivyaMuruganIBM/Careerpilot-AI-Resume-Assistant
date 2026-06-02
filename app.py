import streamlit as st

from resume_parser import parse_resume
from llm_analysis import (
    get_llm_client,
    analyze_resume,
    generate_ats_score,
    suggest_improvements,
    generate_interview_questions,
    evaluate_mock_answer,
    skill_gap_analysis,
)

st.set_page_config(
    page_title="AI Resume Analyzer & Interview Coach",
    page_icon="🎯",
    layout="wide",
)


# st.markdown("""
# ### Smart Resume Analysis, ATS Optimization & Interview Preparation

# Transform your resume into a recruiter-ready profile with AI-powered ATS scoring, personalized resume feedback, skill gap analysis, and mock interview coaching.
# """)

st.markdown(
    """
    <div style="text-align:center; padding:20px;">
        <h1 style="font-size:52px; color:#2563EB;">
            CareerPilot AI
        </h1>
        <h3 style="color:#64748B;">
            AI-Powered Resume Analysis, ATS Optimization & Interview Coaching
        </h3>
        <p style="font-size:18px;">
            Your AI-powered career assistant to optimize resumes,
            improve ATS scores, identify skill gaps, and master interviews.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Sidebar
with st.sidebar:
    st.header("⚙️ Setup")

    provider = st.selectbox(
        "Choose LLM Provider",
        ["OpenAI", "Gemini"]
    )

    api_key = st.text_input(
        f"{provider} API Key",
        type="password",
        placeholder="Paste your API key here..."
    )

    st.markdown("---")

    st.markdown("### 📁 Upload Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF or DOCX)",
        type=["pdf", "docx"],
        help="Supports PDF and DOCX formats",
    )

# Validation
if not api_key:
    st.warning("👈 Please enter your API key in the sidebar to get started.")
    st.stop()

if not uploaded_file:
    st.info("👈 Upload your resume in the sidebar to begin analysis.")
    st.stop()


@st.cache_data(show_spinner="Parsing resume...")
def cached_parse(file_name, file_bytes):
    class FakeFile:
        def __init__(self, name, data):
            self.name = name
            self._data = data

        def read(self):
            return self._data

    return FakeFile(file_name, file_bytes)


# Parse Resume
try:
    resume_bytes = uploaded_file.read()
    uploaded_file.seek(0)

    class BytesFile:
        def __init__(self, name, data):
            self.name = name
            self._data = data

        def read(self):
            return self._data

    fake_file = BytesFile(uploaded_file.name, resume_bytes)
    resume_text = parse_resume(fake_file)

    if not resume_text.strip():
        st.error(
            "Could not extract text from the uploaded file. Please try a different file."
        )
        st.stop()

    with st.sidebar:
        st.success(f"✅ Resume loaded: {uploaded_file.name}")

    with st.expander("Preview extracted text"):
        st.text(
            resume_text[:1000] +
            ("..." if len(resume_text) > 1000 else "")
        )

except Exception as e:
    st.error(f"Error parsing resume: {e}")
    st.stop()

# Initialize LLM Client
try:
    client = get_llm_client(provider, api_key)

except Exception as e:
    st.error(f"Could not connect to {provider}: {e}")
    st.stop()

# Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    [
        "📊 Resume Analysis",
        "🤖 ATS Score",
        "✍️ Improvements",
        "❓ Interview Questions",
        "🎤 Mock Interview",
        "🔍 Skill Gap Analysis",
    ]
)

# Resume Analysis
with tab1:
    st.header("📊 Resume Analysis")

    st.markdown(
        "AI evaluates your skills, experience, education, projects, and certifications."
    )

    if st.button(
        "Analyze My Resume",
        key="analyze_btn",
        type="primary"
    ):
        with st.spinner("Analyzing your resume..."):
            result = analyze_resume(
                provider,
                client,
                resume_text
            )
            st.markdown(result)

# ATS Score
with tab2:
    st.header("🤖 ATS Score Generator")

    st.markdown(
        "Find out how well your resume performs against Applicant Tracking Systems (ATS)."
    )

    if st.button(
        "Generate ATS Score",
        key="ats_btn",
        type="primary"
    ):
        with st.spinner("Calculating your ATS score..."):
            result = generate_ats_score(
                provider,
                client,
                resume_text
            )
            st.markdown(result)

# Improvements
with tab3:
    st.header("✍️ Resume Improvement Suggestions")

    st.markdown(
        "AI rewrites your weak resume bullet points with stronger, quantified statements."
    )

    if st.button(
        "Get Improvement Suggestions",
        key="improve_btn",
        type="primary"
    ):
        with st.spinner("Generating improvement suggestions..."):
            result = suggest_improvements(
                provider,
                client,
                resume_text
            )
            st.markdown(result)

# Interview Questions
with tab4:
    st.header("❓ Interview Question Generator")

    st.markdown(
        "Get personalized interview questions generated from your actual resume."
    )

    job_role = st.text_input(
        "Target Job Role (optional)",
        placeholder="e.g. Data Analyst, Software Engineer, Product Manager"
    )

    if st.button(
        "Generate Interview Questions",
        key="questions_btn",
        type="primary"
    ):
        with st.spinner(
            "Generating personalized interview questions..."
        ):
            result = generate_interview_questions(
                provider,
                client,
                resume_text,
                job_role or None
            )

            st.session_state["generated_questions_text"] = result
            st.markdown(result)

    elif "generated_questions_text" in st.session_state:
        st.markdown(
            st.session_state["generated_questions_text"]
        )

# Mock Interview
with tab5:
    st.header("🎤 AI Mock Interview")

    st.markdown(
        "Practice answering questions and get instant AI feedback on your responses."
    )

    if "mock_questions" not in st.session_state:
        st.session_state["mock_questions"] = [
            "Tell me about yourself.",
            "What is your greatest strength?",
            "Describe a challenging project you worked on.",
            "Where do you see yourself in 5 years?",
            "Why should we hire you?",
        ]

    with st.expander("✏️ Customize Interview Questions"):
        custom_q = st.text_area(
            "Enter questions (one per line)",
            value="\n".join(
                st.session_state["mock_questions"]
            ),
            height=150,
        )

        if st.button("Update Questions"):
            st.session_state["mock_questions"] = [
                q.strip()
                for q in custom_q.split("\n")
                if q.strip()
            ]
            st.success("Questions updated!")

    for i, question in enumerate(
        st.session_state["mock_questions"]
    ):
        st.markdown(f"**Q{i+1}: {question}**")

        answer = st.text_area(
            "Your answer",
            key=f"answer_{i}",
            placeholder="Type your answer here...",
            height=100,
        )

        if st.button(
            f"Get Feedback for Q{i+1}",
            key=f"feedback_btn_{i}"
        ):
            if not answer.strip():
                st.warning(
                    "Please type an answer before requesting feedback."
                )
            else:
                with st.spinner(
                    "Evaluating your answer..."
                ):
                    feedback = evaluate_mock_answer(
                        provider,
                        client,
                        question,
                        answer,
                    )
                    st.markdown(feedback)

        st.markdown("---")

# Skill Gap Analysis
with tab6:
    st.header("🔍 Skill Gap Analysis")

    st.markdown(
        "Paste a job description to see how your resume compares — and what skills to build next."
    )

    job_description = st.text_area(
        "Paste the Job Description here",
        placeholder="Copy and paste the full job description from the job posting...",
        height=200,
    )

    if st.button(
        "Analyze Skill Gap",
        key="gap_btn",
        type="primary"
    ):
        if not job_description.strip():
            st.warning(
                "Please paste a job description to compare against."
            )
        else:
            with st.spinner(
                "Comparing your resume to the job description..."
            ):
                result = skill_gap_analysis(
                    provider,
                    client,
                    resume_text,
                    job_description,
                )
                st.markdown(result)

# Footer
st.markdown("---")

st.markdown(
    """
    <div style='text-align:center;
                color:gray;
                padding:15px;'>

    AI Resume Analyzer & Interview Coach<br>
    Developed by <b>Divya Murugan</b><br>
    Powered by Streamlit, Gemini AI & OpenAI

    </div>
    """,
    unsafe_allow_html=True,
)