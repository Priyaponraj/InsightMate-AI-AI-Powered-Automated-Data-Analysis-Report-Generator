
from llm.gemini_client import generate_ai_response

response = generate_ai_response(
    "Explain what a Data Analyst does in three simple sentences."
)

print(response)
