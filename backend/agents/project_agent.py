"""
Project Agent - Suggests progressive hands-on projects.
"""
from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0)


class ProjectCoachAgent:
    def suggest(self, intake_data: dict) -> dict:
        prompt = f"""Suggest 4 progressive real-world projects for someone learning {intake_data['interest']} at {intake_data['level']} level. Projects should be practical and portfolio-worthy.

Return ONLY valid JSON:
{{"projects": [{{"level": "beginner", "title": "project name", "description": "clear description of what to build", "skills_used": ["skill1", "skill2", "skill3"], "estimated_time": "1 week"}}, {{"level": "beginner", "title": "project name", "description": "description", "skills_used": ["skill1", "skill2"], "estimated_time": "1 week"}}, {{"level": "intermediate", "title": "project name", "description": "description", "skills_used": ["skill1", "skill2", "skill3"], "estimated_time": "2-3 weeks"}}, {{"level": "advanced", "title": "project name", "description": "description", "skills_used": ["skill1", "skill2", "skill3"], "estimated_time": "1 month"}}]}}"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert assistant. Return valid JSON only. No markdown, no backticks. Suggest real, practical projects."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1200
        )
        return json.loads(response.choices[0].message.content.strip())
