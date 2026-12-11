from dotenv import load_dotenv
from langchain_groq import ChatGroq

from langchain_core.runnables import(
  RunnableBranch,
  RunnableParallel,
  RunnablePassthrough,
  RunnableLambda
  
)


from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from prompts import(
     programming_prompt,
     math_prompt,
     general_prompt,
     summary_prompt
)

from schemas import ChatbotResponse

load_dotenv()

model = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature=0,
)

parser= StrOutputParser()

programming_chain= RunnablePassthrough.assign(
    category=lambda x: "Programming",
    answer = programming_prompt |model| parser
)

math_chain= RunnablePassthrough.assign(
    category=lambda x: "Math",
    answer = math_prompt |model| parser
)
general_chain= RunnablePassthrough.assign(
    category=lambda x: "General",
    answer = general_prompt |model| parser
)

def is_programming_question(x):
    question =x["question"].lower()

    keywords = ["python", "java" , "programming" , "code" , "function"]

    return any(word in question for word in keywords)

def is_math_question(x):
    question =x["question"].lower()

    keywords = ["math", "equation" , "calculate" , "formula" , "algebra"]

    return any(word in question for word in keywords)



branch = RunnableBranch(
    (is_programming_question,programming_chain),
    (is_math_question,math_chain),
    general_chain

)

summary_chain = summary_prompt| model| parser

parallel_chain= RunnableParallel(
    routed= branch,
    summary= summary_chain
)

def prepare_output(x):
    routed=x["routed"]

    return{
        "question": routed["question"],
        "answer": routed["answer"],
        "summary": x["summary"],
        "category": routed["category"],
    }

final_prompt = PromptTemplate.from_template(
    """
    Create a structured response based on the following information:

    Question: {question}
    Answer: {answer}
    Summary: {summary}
    Category: {category}

    Preserve the given answer ,summary and category.
    Generate a confidence score between 0 and 1.
    Provide relevant keywords.
    """
)


structured_model = model.with_structured_output(
    ChatbotResponse,
    method="json_schema",
    strict=True
    )

chatbot=(
    parallel_chain
    |RunnableLambda(prepare_output)
    |final_prompt
    |structured_model
)

def get_response(question):
    return chatbot.invoke({
        "question": question
    })

if __name__== "__main__":

    response = get_response(
        "solve this equation: 2x+5=15"
    )

    print("\n Answer:",response.answer)
    print("\n Summary:",response.summary)
    print("\n Confidence:",response.confidence)
    print("\n Category:",response.category)
    print("\n Keywords:",response.keywords)