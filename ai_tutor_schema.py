from pydantic import BaseModel

class CreateQuestionAI(BaseModel):
    selected_question: str

class PublicQuestionAI(BaseModel):
    selected_answer: str