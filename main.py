from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from database import init_db, get_session
from models import Conversation
from advisor import generate_advice
from sqlmodel import select
from datetime import datetime

app = FastAPI(title="Career Advisor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class CareerRequest(BaseModel):
    interest: str

@app.on_event("startup")
def startup():
    init_db()

@app.post("/advice")
def advice(req: CareerRequest):
    interest = req.interest.strip()
    if not interest:
        return {"advice": "Please enter a valid interest."}

    answer = generate_advice(interest)

    # Save conversation to DB
    conv = Conversation(question=interest, answer=answer, timestamp=datetime.utcnow())
    session = get_session()
    session.add(conv)
    session.commit()
    session.refresh(conv)
    session.close()

    return {"advice": answer}

@app.get("/history")
def history(limit: int = 50):
    session = get_session()
    statement = select(Conversation).order_by(Conversation.timestamp.desc()).limit(limit)
    results = session.exec(statement).all()
    session.close()
    return [
        {"id": c.id, "question": c.question, "answer": c.answer, "timestamp": c.timestamp.isoformat()}
        for c in reversed(results)
    ]

@app.get("/")
def root():
    return {"message": "Career Advisor API running"}
