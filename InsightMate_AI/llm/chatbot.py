
from llm.gemini_client import generate_ai_response
from prompt_templates import get_chatbot_prompt


def answer_data_question(question, findings):
    """
    Answer user questions using Gemini
    and the prepared dataset analysis findings.
    """

    try:
        # Check whether the question is empty
        if not question or not question.strip():
            return "Please enter a question."

        # Check whether analysis findings are available
        if not findings or "error" in findings:
            return "No valid dataset analysis is available."

        # Generate chatbot prompt
        prompt = get_chatbot_prompt(
            question=question,
            findings=findings
        )

        # Get response from Gemini
        response = generate_ai_response(prompt)

        return response

    except Exception as e:
        return f"Unable to answer your question: {str(e)}"
