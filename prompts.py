from langchain_core.prompts import PromptTemplate

programming_prompt = PromptTemplate.from_template(

    """"
    You are an expert Programmer Tutor.

    Explain the following topic in simple English.
    Include a simple example when useful.

    Topic: {question}

    """
)

math_prompt = PromptTemplate.from_template(
    """"
    You are an expert Mathematics Tutor.

    Explain the following problem step by step.
    Show the necessary formulas and calculations.

    Question: {question}

    """
)

general_prompt = PromptTemplate.from_template(

    """"
    You are an helpful AI assistant.

    Answer the following question clearly and accurately.

    Question: {question}

    """
)

answer_prompt = PromptTemplate.from_template(

    """"

    Answer the following question in detail using simple English.

    Question: {question}

    """
)
summary_prompt = PromptTemplate.from_template(
    """
    Summarize the answer to the following question 
    in maximum 2 sentences.

    Question: {question}

    """

)

