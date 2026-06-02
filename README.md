# AI Resume Analyzer & Interview Coach

A GenAI-powered web application that helps job seekers improve their resumes and prepare for interviews using Large Language Models (OpenAI GPT or Google Gemini).

## Features

- **Resume Analysis** — AI evaluates skills, education, experience, projects, and certifications
- **ATS Score Generator** — See how your resume scores against Applicant Tracking Systems
- **Resume Improvement Suggestions** — AI rewrites weak bullet points with stronger, quantified statements
- **Interview Question Generator** — Personalized questions based on your actual resume
- **AI Mock Interview** — Practice answering questions and get instant AI feedback
- **Skill Gap Analysis** — Compare your resume against a job description and get an action plan

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Get an API Key

- **OpenAI:** https://platform.openai.com/api-keys
- **Gemini:** https://aistudio.google.com/app/apikey

### 3. Run the app

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`.

### 4. Use the app

1. In the sidebar, select your LLM provider (OpenAI or Gemini)
2. Paste your API key
3. Upload your resume (PDF or DOCX)
4. Navigate through the tabs to use each feature

## Project Structure

```
resume_analyzer/
│
├── app.py               # Main Streamlit application
├── check_models.py      # Verify Gemini/OpenAI models
├── resume_parser.py     # PDF and DOCX text extraction
├── llm_analysis.py      # All LLM prompt functions
├── interview_coach.py   # Mock interview session logic
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── resumes/             # Folder to store sample resumes (optional)
```

## Technologies Used

| Component     | Technology              |
|---------------|-------------------------|
| Frontend      | Streamlit               |
| Backend       | Python                  |
| LLM           | OpenAI GPT / Google Gemini |
| Resume Reader | PyPDF2                  |
| DOCX Reader   | python-docx             |

## Future Enhancements

- Voice-based Interview Practice
- AI Cover Letter Generator
- Job Description Matching Score
- Multi-Agent Architecture (Resume Agent, ATS Agent, Interview Agent, Career Advisor Agent)

## Author

**Divya Murugan**  
AI / Data Analytics Trainer | GenAI & LLM Models