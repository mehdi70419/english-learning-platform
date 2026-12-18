

from fastapi import FastAPI,HTTPException
app = FastAPI()


from pydantic import BaseModel

class CreateQuestionAI(BaseModel):
    selected_question: str

@app.post("/ask/question")
def ask_ai(question:CreateQuestionAI):
    response = "that's the difference between them"
    return {"selected_answer":response}

