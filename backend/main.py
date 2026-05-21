"""
AI Career Roadmap Agent - FastAPI Backend (v2.1)
Production-stable API with proper validation and error handling.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import sys
import os
import logging

# Setup
sys.path.append(os.path.dirname(__file__))
load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

from orchestrator import Orchestrator
from agents.quiz_agent import QuizAgent
from agents.resume_agent import ResumeAgent

app = FastAPI(title="AI Career Roadmap Agent", version="2.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Validated Request Models ---
VALID_INTERESTS = ["AI", "Web Development", "Data Science", "Cybersecurity", "Cloud Computing", "Mobile Development", "Blockchain", "Game Development"]
VALID_LEVELS = ["beginner", "intermediate", "advanced"]


class GenerateInput(BaseModel):
    interest: str = Field(..., min_length=1)
    level: str = Field(default="beginner")
    goal: str = Field(default="Get a Job", min_length=1)


class QuizInput(BaseModel):
    interest: str = Field(..., min_length=1)


class ResumeInput(BaseModel):
    interest: str = Field(..., min_length=1)
    level: str = Field(default="beginner")
    goal: str = Field(default="Get a Job")
    name: str = Field(default="User", min_length=1, max_length=100)


# --- Routes ---
@app.get("/")
def serve_frontend():
    """Serve the single-page frontend."""
    path = os.path.join(os.path.dirname(__file__), "..", "frontend", "index.html")
    return FileResponse(path)


@app.get("/api/health")
def health():
    """Health check."""
    return {"status": "ok", "version": "2.1.0"}


@app.post("/generate")
def generate(data: GenerateInput):
    """Generate complete career roadmap with all agents."""
    logger.info(f"[GENERATE] interest={data.interest} level={data.level} goal={data.goal}")
    try:
        result = Orchestrator().run(data.dict())
        return result
    except Exception as e:
        logger.error(f"[GENERATE FAILED] {e}")
        return {"success": False, "error": "Something went wrong. Please try again."}


@app.post("/quiz")
def quiz(data: QuizInput):
    """Generate skill assessment quiz."""
    logger.info(f"[QUIZ] interest={data.interest}")
    try:
        result = QuizAgent().generate({"interest": data.interest})
        return {"success": True, "quiz": result}
    except Exception as e:
        logger.error(f"[QUIZ FAILED] {e}")
        return {"success": False, "error": "Quiz generation failed. Please try again."}


@app.post("/resume")
def resume(data: ResumeInput):
    """Generate ATS-optimized resume content."""
    logger.info(f"[RESUME] name={data.name} interest={data.interest}")
    try:
        intake = {"interest": data.interest, "level": data.level, "goal": data.goal}
        result = ResumeAgent().generate(intake, {"name": data.name})
        return {"success": True, "resume": result}
    except Exception as e:
        logger.error(f"[RESUME FAILED] {e}")
        return {"success": False, "error": "Resume generation failed. Please try again."}
