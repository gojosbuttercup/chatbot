from fastapi import APIRouter
from app.schemas.chat import ChatRequest, ChatResponse
from app.rag.retriever import retrieve_context
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)

router = APIRouter(tags=["Chat"])

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    context = retrieve_context(request.message)

    prompt = f"""
Use the context below to answer the question.

Context:
{context}

Question:
{request.message}
"""

    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return ChatResponse(answer=response.choices[0].message.content)
