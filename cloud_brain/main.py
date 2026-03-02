from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from self_improvement.code_review import CodeReviewAgent
from self_improvement.refactor import AutoRefactor
from self_improvement.analyzer import PerformanceAnalyzer

app = FastAPI(title="Cloud Brain - Self-Improving Engine")

reviewer = CodeReviewAgent()
refactorer = AutoRefactor()
analyzer = PerformanceAnalyzer()

class TaskRequest(BaseModel):
    command: str
    user_id: str

class ExecutionStep(BaseModel):
    order: int
    action: str
    params: dict

class ExecutionPlan(BaseModel):
    steps: List[ExecutionStep]

class ImproveRequest(BaseModel):
    code: str

@app.post("/plan", response_model=ExecutionPlan)
async def generate_plan(request: TaskRequest):
    return ExecutionPlan(steps=[
        ExecutionStep(order=1, action="navigate", params={"url": "https://facebook.com"}),
        ExecutionStep(order=2, action="parse_dom", params={})
    ])

@app.post("/improve")
async def self_improve(request: ImproveRequest):
    review_result = reviewer.review(request.code)
    improved_code = refactorer.refactor(request.code)
    return {"review": review_result, "improved_code": improved_code}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
