from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0)


class WeeklyPlanAgent:
    def generate(self, intake_data: dict) -> dict:
        prompt = f"""Create a 4-week study plan for someone learning {intake_data['interest']} at {intake_data['level']} level.

Return ONLY valid JSON:
{{"weeks": [{{"week": 1, "theme": "week theme", "daily_tasks": [{{"day": "Monday", "task": "task description", "duration": "2 hours"}}, {{"day": "Tuesday", "task": "task description", "duration": "2 hours"}}, {{"day": "Wednesday", "task": "task description", "duration": "3 hours"}}, {{"day": "Thursday", "task": "task description", "duration": "2 hours"}}, {{"day": "Friday", "task": "task description", "duration": "3 hours"}}, {{"day": "Saturday", "task": "task description", "duration": "2 hours"}}, {{"day": "Sunday", "task": "Rest day / optional reading", "duration": "1 hour"}}], "weekly_goal": "goal for this week"}}, {{"week": 2, "theme": "week theme", "daily_tasks": [{{"day": "Monday", "task": "task", "duration": "2 hours"}}, {{"day": "Tuesday", "task": "task", "duration": "2 hours"}}, {{"day": "Wednesday", "task": "task", "duration": "3 hours"}}, {{"day": "Thursday", "task": "task", "duration": "2 hours"}}, {{"day": "Friday", "task": "task", "duration": "3 hours"}}, {{"day": "Saturday", "task": "task", "duration": "2 hours"}}, {{"day": "Sunday", "task": "Rest", "duration": "1 hour"}}], "weekly_goal": "goal"}}, {{"week": 3, "theme": "week theme", "daily_tasks": [{{"day": "Monday", "task": "task", "duration": "2 hours"}}, {{"day": "Tuesday", "task": "task", "duration": "2 hours"}}, {{"day": "Wednesday", "task": "task", "duration": "3 hours"}}, {{"day": "Thursday", "task": "task", "duration": "2 hours"}}, {{"day": "Friday", "task": "task", "duration": "3 hours"}}, {{"day": "Saturday", "task": "task", "duration": "2 hours"}}, {{"day": "Sunday", "task": "Rest", "duration": "1 hour"}}], "weekly_goal": "goal"}}, {{"week": 4, "theme": "week theme", "daily_tasks": [{{"day": "Monday", "task": "task", "duration": "2 hours"}}, {{"day": "Tuesday", "task": "task", "duration": "2 hours"}}, {{"day": "Wednesday", "task": "task", "duration": "3 hours"}}, {{"day": "Thursday", "task": "task", "duration": "2 hours"}}, {{"day": "Friday", "task": "task", "duration": "3 hours"}}, {{"day": "Saturday", "task": "task", "duration": "2 hours"}}, {{"day": "Sunday", "task": "Rest", "duration": "1 hour"}}], "weekly_goal": "goal"}}]}}"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert assistant. Return valid JSON only. No markdown, no backticks, no extra text."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=3000
        )
        return json.loads(response.choices[0].message.content.strip())
