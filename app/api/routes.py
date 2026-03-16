from fastapi import APIRouter
from app.models.schemas import QuestionRequest, AnswerResponse
from app.services.rag_pipeline import ask_rag

router = APIRouter()

@router.get("/health")
def health_check():
    return {
        "status": "ok"
    }

# Add /ask Endpoint
@router.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):

    question = request.question

    answer = ask_rag(question)

    return AnswerResponse(answer=answer)