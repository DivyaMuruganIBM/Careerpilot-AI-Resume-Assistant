from llm_analysis import evaluate_mock_answer


def run_mock_interview_session(provider: str, client, questions: list[str], answers: list[str]) -> list[dict]:
    results = []
    for question, answer in zip(questions, answers):
        feedback = evaluate_mock_answer(provider, client, question, answer)
        results.append({
            "question": question,
            "answer": answer,
            "feedback": feedback,
        })
    return results
