import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# In-memory storage for answers, now a dictionary
# { "username": [{"question": "...", "answer": "..."}] }
answers_storage: Dict[str, List[BaseModel]] = {}

# Models
class Answer(BaseModel):
    question: str
    answer: str

# Questions from environment variables, plus the mandatory name question.
BASE_QUESTIONS = os.getenv("QUESTIONS", "What is your quest?;What is your favorite color?").split(';')
QUESTIONS = ["What is your name?"] + BASE_QUESTIONS

@app.get("/questions")
def get_questions():
    return QUESTIONS

@app.post("/answers")
def post_answers(answers: List[Answer]):
    if not answers or answers[0].question != "What is your name?":
        raise HTTPException(status_code=400, detail="First question must be 'What is your name?'")

    username = answers[0].answer
    if not username:
        raise HTTPException(status_code=400, detail="Username cannot be empty")

    user_answers = answers[1:]
    answers_storage[username] = user_answers
    return {"message": f"Thank you, {username}!"}

@app.get("/answers/{username}")
def get_user_answers(username: str):
    if username not in answers_storage:
        raise HTTPException(status_code=404, detail="User not found")
    return answers_storage[username]

@app.get("/health")
def health_check():
    return {"status": "ok"}

# Mount frontend
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
