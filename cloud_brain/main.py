from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import os
import json
from openai import OpenAI
from self_improvement.code_review import CodeReviewAgent
from self_improvement.refactor import AutoRefactor
from self_improvement.analyzer import PerformanceAnalyzer
from memory import memory

app = FastAPI(title="Cloud Brain - Self-Improving Engine")

def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key: return None
    return OpenAI(api_key=api_key)

client = get_openai_client()
reviewer = CodeReviewAgent()
refactorer = AutoRefactor()
analyzer = PerformanceAnalyzer()

class TaskRequest(BaseModel):
    command: str
    user_id: str
    current_url: Optional[str] = None
    dom_summary: Optional[str] = None

class ExecutionStep(BaseModel):
    order: int
    action: str
    params: Dict[str, Any]

class ExecutionPlan(BaseModel):
    steps: List[ExecutionStep]
    reasoning: Optional[str] = None

class ImproveRequest(BaseModel):
    code: str

SYSTEM_PROMPT = """
You are an advanced AI Browser Automation Planner. Your goal is to translate user commands into a sequence of precise browser actions.
Supported actions:
- navigate: {"url": "..."}
- click: {"selector": "..."}
- type: {"selector": "...", "text": "..."}
- wait: {"timeout": milliseconds}
- scroll: {"direction": "up"|"down", "amount": pixels}
- capture_screenshot: {}
- save_session: {}

Return a JSON object with:
- reasoning: Short explanation of your plan.
- steps: Array of {order: int, action: string, params: object}
"""

@app.post("/plan", response_model=ExecutionPlan)
async def generate_plan(request: TaskRequest):
    if not client:
        return ExecutionPlan(
            reasoning="Mock plan due to missing OpenAI key",
            steps=[
                ExecutionStep(order=1, action="navigate", params={"url": "https://facebook.com"}),
                ExecutionStep(order=2, action="wait", params={"timeout": 2000}),
                ExecutionStep(order=3, action="capture_screenshot", params={})
            ]
        )

    try:
        response = client.chat.completions.create(
            model="gpt-4-turbo-preview",
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"URL: {request.current_url}. Command: {request.command}"}
            ]
        )

        plan_data = json.loads(response.choices[0].message.content)
        return ExecutionPlan(
            reasoning=plan_data.get("reasoning"),
            steps=[ExecutionStep(**step) for step in plan_data.get("steps", [])]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/improve")
async def self_improve(request: ImproveRequest):
    review_result = reviewer.review(request.code)
    improved_code = refactorer.refactor(request.code)
    memory.save(f"improvement_{hash(request.code)}", {
        "original": request.code,
        "review": review_result,
        "improved": improved_code
    })
    return {"review": review_result, "improved_code": improved_code}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
