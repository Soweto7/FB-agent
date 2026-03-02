from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from automation import automation
import httpx
import os

app = FastAPI(title="Local Executor")

CLOUD_BRAIN_URL = os.getenv("CLOUD_BRAIN_URL", "http://localhost:8000")

class ActionRequest(BaseModel):
    action: str
    params: dict

@app.post("/execute")
async def execute_action(request: ActionRequest):
    try:
        if request.action == "high_level":
            # Call Cloud Brain to get an execution plan
            async with httpx.AsyncClient() as client:
                resp = await client.post(
                    f"{CLOUD_BRAIN_URL}/plan",
                    json={"command": request.params.get("command"), "user_id": "extension_user"}
                )
                plan = resp.json()

            results = []
            for step in plan.get("steps", []):
                res = await automation.run(step["action"], step["params"])
                results.append(res)
            return {"status": "success", "results": results}

        else:
            result = await automation.run(request.action, request.params)
            return {"status": "success", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.on_event("shutdown")
async def shutdown_event():
    await automation.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
