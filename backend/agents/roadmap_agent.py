"""Roadmap Agent - Generates actionable 3-phase learning roadmap."""
from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0)


class RoadmapAgent:
    def generate(self, intake_data: dict) -> dict:
        prompt = f"""Create a realistic, actionable 3-phase career roadmap for: {intake_data['interest']}
Level: {intake_data['level']} | Goal: {intake_data['goal']}

Rules:
- Each skill must be specific and learnable (e.g. "Build REST APIs with FastAPI" not just "Backend")
- Milestones must describe a concrete portfolio project
- Durations should be realistic for someone studying 2-3 hours daily
- Phase 3 must make someone genuinely job-ready

Return ONLY this JSON structure:
{{"phases":[{{"phase":1,"title":"Foundation","duration":"Month 1-2","skills":["specific skill 1","specific skill 2","specific skill 3","specific skill 4","specific skill 5"],"milestone":"Build X that demonstrates Y"}},{{"phase":2,"title":"Applied Skills","duration":"Month 3-4","skills":["skill1","skill2","skill3","skill4","skill5"],"milestone":"Build X that demonstrates Y"}},{{"phase":3,"title":"Job Ready","duration":"Month 5-6","skills":["skill1","skill2","skill3","skill4","skill5"],"milestone":"Build X that demonstrates Y"}}]}}"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a senior career advisor. Return ONLY valid JSON. No markdown fences. Be specific and practical."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.6,
            max_tokens=1000
        )
        text = response.choices[0].message.content.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        return json.loads(text.strip())
