Multi_Expert AI Chatbot

An AI chatbot bulit using Langchain and Stramlit that handles Programming ,Math and General knowledge question

## Features
- Handles Programing ,Math and General question
- Use RunnableBranch for question routing
- Use RunableParallel for parallel execution
- Uses Pydantic for structured output
- Display answer,summary,category,confidence and keywords
- Maintains chat history
- Supports clear chat

## Techonologies used
- Python
- LangChain
- Groq API
- Pydantic
- Streamlit

## project Structure
```text
 multi-expert-ai-chatbot/
│
├── app.py
├── chatbot.py
├── prompts.py
├── schemas.py
├── parallel_test.py
├── structured_test.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation
# 1. Clone the repository
```text
git clone https://github.com/Rubait-islam-jami/multi-expert-ai-chatbot
cd multi-expert-ai-chatbot
```
# 2. Install dependencies
```text
pip install -r requirements.txt
```
# 3. Set up API Key
```text
GROQ_API_KEY =your_groq_api_key_here
```
# 4. Run The Application
```text
pip install -r requirements.txt
```
## OUTPUT
![Chatbot-Output](screenshots/chatbot-output.png)

The chatbot provides:

- answer
- summary
- Category
- confidence Score
- keywords