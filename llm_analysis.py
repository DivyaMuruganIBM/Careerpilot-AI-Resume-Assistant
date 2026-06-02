import os
from typing import Optional


def get_llm_client(provider: str, api_key: str):
    if provider == "OpenAI":
        from openai import OpenAI
        return OpenAI(api_key=api_key)

    elif provider == "Gemini":
        import google.generativeai as genai

        genai.configure(api_key=api_key)

        # Updated Gemini model
        return genai.GenerativeModel("models/gemini-flash-latest")

    else:
        raise ValueError(f"Unsupported provider: {provider}")


def call_llm(provider: str, client, prompt: str) -> str:
    try:
        if provider == "OpenAI":
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
            )

            return response.choices[0].message.content.strip()

        elif provider == "Gemini":
            response = client.generate_content(prompt)
            return response.text.strip()

        else:
            raise ValueError(f"Unsupported provider: {provider}")

    except Exception as e:
        return f"❌ API Error:\n\n{str(e)}"

def analyze_resume(provider: str, client, resume_text: str) -> str:
    prompt = f"""
You are an expert career advisor and resume analyst.

Analyze the following resume and provide:

1. Strengths
   - Key skills
   - Relevant experience
   - Qualifications

2. Areas to Improve
   - Missing skills
   - Weak sections
   - Gaps

3. Overall Summary
   - 2-3 sentence assessment

Resume:
{resume_text}
"""

    return call_llm(provider, client, prompt)


def generate_ats_score(provider: str, client, resume_text: str) -> str:
    prompt = f"""
You are an ATS expert.

Analyze this resume and provide:

1. ATS Score out of 100
2. Reasons for the score
3. 3 Quick improvements

Resume:
{resume_text}
"""

    return call_llm(provider, client, prompt)


def suggest_improvements(provider: str, client, resume_text: str) -> str:
    prompt = f"""
You are a professional resume writer.

Review the resume and provide:

1. Weak bullet points
2. Improved versions
3. Additional recommendations

Format:

Before:
[Original]

After:
[Improved]

Resume:
{resume_text}
"""

    return call_llm(provider, client, prompt)


def generate_interview_questions(
    provider: str,
    client,
    resume_text: str,
    job_role: Optional[str] = None
) -> str:

    role_context = (
        f"for the role of {job_role}"
        if job_role
        else "based on the candidate's background"
    )

    prompt = f"""
You are an experienced interviewer.

Based on the resume below, generate 10 interview questions {role_context}.

Include:

- Technical questions
- Behavioral questions
- Project-based questions
- Professional questions

For each question:
- Question
- What the interviewer is testing

Resume:
{resume_text}
"""

    return call_llm(provider, client, prompt)


def evaluate_mock_answer(
    provider: str,
    client,
    question: str,
    answer: str
) -> str:

    prompt = f"""
You are an interview coach.

Question:
{question}

Candidate Answer:
{answer}

Evaluate:

1. Confidence (/10)
2. Communication (/10)
3. Content Relevance (/10)
4. Structure (/10)

Also provide:

- Strengths
- Areas for Improvement
- Improved Sample Answer
"""

    return call_llm(provider, client, prompt)


def skill_gap_analysis(
    provider: str,
    client,
    resume_text: str,
    job_description: str
) -> str:

    prompt = f"""
You are a career strategist.

Compare the resume against the job description.

Provide:

1. Matching Skills
2. Missing Skills
3. Match Percentage
4. Top 5 Recommendations

Resume:
{resume_text}

Job Description:
{job_description}
"""

    return call_llm(provider, client, prompt)