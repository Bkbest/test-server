from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class MultiplyRequest(BaseModel):
    a: float
    b: float


class MultiplyResponse(BaseModel):
    result: float


@app.post("/multiply", response_model=MultiplyResponse)
def multiply(request: MultiplyRequest):
    """Multiply two numbers and return the result."""
    result = request.a * request.b
    return MultiplyResponse(result=result)


@app.get("/")
def read_root():
    """Root endpoint."""
    return {"message": "FastAPI Multiply Server", "usage": "POST /multiply with {\"a\": number, \"b\": number}"}
