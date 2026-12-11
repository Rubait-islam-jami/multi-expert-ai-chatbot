from pydantic import BaseModel,Field
class ChatbotResponse(BaseModel):
    answer: str = Field(
        description= "Detailed answer to user's question"
    )
    summary: str= Field(
        description= "Short summary of the answer"
    )

    confidence:float = Field(
        ge=0,
        le=1,
        description= "Confidence score between 0 and 1"
    )
    category: str= Field(
        description = "Question category: Programing,Math, or General"
    )
    keywords: list[str]= Field(
        description = "Important keywords related to the answer"
    )