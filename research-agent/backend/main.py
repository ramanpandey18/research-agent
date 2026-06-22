# backend/main.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.env"))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Create FastAPI app FIRST before anything else
app = FastAPI(
    title="Multi-Agent Research Assistant",
    description="3-agent pipeline: Planner → Researcher → Writer",
    version="1.0.0"
)

# Allow React frontend to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import graph AFTER app is created
from graph import build_graph

# ---------- Request / Response Models ----------
class ResearchRequest(BaseModel):
    query: str

class ResearchResponse(BaseModel):
    report:         str
    sub_questions:  list
    search_results: list


# ---------- Routes ----------
@app.get("/")
def root():
    return {
        "status": "running",
        "message": "Multi-Agent Research Assistant API is live 🚀"
    }


@app.post("/research", response_model=ResearchResponse)
async def research(req: ResearchRequest):
    if not req.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    if len(req.query) > 500:
        raise HTTPException(status_code=400, detail="Query too long (max 500 chars)")

    print(f"\n📩 New request: '{req.query}'")

    try:
        graph = build_graph()
        result = graph.invoke({
            "query":          req.query,
            "sub_questions":  [],
            "search_results": [],
            "final_report":   ""
        })

        return ResearchResponse(
            report=result["final_report"],
            sub_questions=result["sub_questions"],
            search_results=result["search_results"]
        )

    except Exception as e:
        print(f"❌ Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))