from fastapi import FastAPI
from pydantic import BaseModel
import asyncio
from automation import BrowserAutomation

app = FastAPI(title="Local Executor")
automation = BrowserAutomation()

class ActionRequest(BaseModel):
    action: str
    params: dict

@app.post("/execute")
async def execute_action(request: ActionRequest):
    result = await automation.run(request.action, request.params)
    return {"status": "success", "result": result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
