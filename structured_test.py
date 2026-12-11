from dotenv import load_dotenv
from langchain_groq import ChatGroq
from schemas import ChatbotResponse

load_dotenv()

model = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature=0
)

structured_model = model.with_structured_output(ChatbotResponse)

response = structured_model.invoke(
    "What is Python?Explain briefly."
)

print("Answer:",response.answer)
print("Summary:",response.summary)
print("Confidence:",response.confidence)
print("Category:",response.category)
print("Keywords:",response.keywords)

print("\n Full Response:")
print(response)