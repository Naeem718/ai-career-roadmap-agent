from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0)


class ResumeAgent:
    def generate(self, intake_data: dict, user_info: dict = None) -> dict:
        name = user_info.get("name", "User") if user_info else "User"
        prompt = f"""Generate a professional ATS-optimized resume content for {name} who is targeting a career in {intake_data['interest']} at {intake_data['level']} level. Goal: {intake_data['goal']}.

Return ONLY valid JSON:
{{"summary": "A 2-3 sentence professional summary", "skills_section": ["skill1", "skill2", "skill3", "skill4", "skill5", "skill6", "skill7", "skill8"], "suggested_projects": [{{"title": "project name", "description": "1 sentence description", "tech_used": "technologies used"}}, {{"title": "project name", "description": "1 sentence description", "tech_used": "technologies used"}}, {{"title": "project name", "description": "1 sentence description", "tech_used": "technologies used"}}], "keywords": ["keyword1", "keyword2", "keyword3", "keyword4", "keyword5", "keyword6", "keyword7", "keyword8", "keyword9", "keyword10"], "ats_score": 85, "tips": ["tip1", "tip2", "tip3"]}}"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert assistant. Return valid JSON only. No markdown, no backticks, no extra text."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        return json.loads(response.choices[0].message.content.strip())
