"""
Orchestrator - Coordinates all AI agents in sequence with proper error isolation.
Each agent failure is caught independently so partial results still return.
"""
from agents.intake_agent import IntakeAgent
from agents.roadmap_agent import RoadmapAgent
from agents.resource_agent import ResourceAgent
from agents.project_agent import ProjectCoachAgent
from agents.interview_agent import InterviewAgent
from agents.salary_agent import SalaryAgent
from agents.weekly_plan_agent import WeeklyPlanAgent
import logging

logger = logging.getLogger(__name__)


class Orchestrator:
    """Runs all agents in sequence. Isolates failures per agent."""

    def run(self, user_input: dict) -> dict:
        # Step 1: Intake (always succeeds - no AI call)
        logger.info("Agent 1/7: Intake")
        intake = IntakeAgent().process(user_input)

        result = {
            "success": True,
            "user_profile": intake,
            "roadmap": None,
            "resources": None,
            "projects": None,
            "interview": None,
            "salary": None,
            "weekly_plan": None,
        }

        # Step 2-7: AI agents with individual error isolation
        agents = [
            ("roadmap", "Agent 2/7: Roadmap", lambda: RoadmapAgent().generate(intake)),
            ("resources", "Agent 3/7: Resources", lambda: ResourceAgent().curate(intake)),
            ("projects", "Agent 4/7: Projects", lambda: ProjectCoachAgent().suggest(intake)),
            ("interview", "Agent 5/7: Interview", lambda: InterviewAgent().generate(intake)),
            ("salary", "Agent 6/7: Salary", lambda: SalaryAgent().generate(intake)),
            ("weekly_plan", "Agent 7/7: Weekly Plan", lambda: WeeklyPlanAgent().generate(intake)),
        ]

        for key, label, fn in agents:
            try:
                logger.info(label)
                result[key] = fn()
            except Exception as e:
                logger.warning(f"{label} failed: {e}")
                result[key] = None  # Partial failure - continue with other agents

        # Check if at least roadmap succeeded
        if result["roadmap"] is None:
            return {"success": False, "error": "Roadmap generation failed. Please try again."}

        return result
