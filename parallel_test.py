from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import StrOutputParser

from prompts import answer_prompt,summary_prompt

load_dotenv()


model = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature=0
)

parser= StrOutputParser()

answer_chain = answer_prompt |model| parser
summary_chain = summary_prompt |model| parser

parallel_chain = RunnableParallel(
    answer=answer_chain,
    summary= summary_chain
)

response = parallel_chain.invoke({
    "question": "What is Python?"

})

print("Main Answer:")
print(response["answer"])

print("\nSummary:")
print(response["summary"])