"""Interview Agent - Generates realistic interview questions with clear answers."""
from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0)


class InterviewAgent:
    def generate(self, intake_data: dict) -> dict:
        prompt = f"""Generate 6 realistic interview questions for a {intake_data['level']}-level {intake_data['interest']} role.

Rules:
- Mix of Technical (3), Behavioral (2), and HR (1) questions
- Hints should guide thinking, not give the answer
- Sample answers should be concise (2-3 sentences max)
- Questions should match the level (don't ask advanced questions to beginners)

Return ONLY valid JSON:
{{"role":"{intake_data['interest']} Developer","questions":[{{"category":"Technical","question":"question","hint":"thinking hint","sample_answer":"concise answer"}},{{"category":"Technical","question":"question","hint":"hint","sample_answer":"answer"}},{{"category":"Technical","question":"question","hint":"hint","sample_answer":"answer"}},{{"category":"Behavioral","question":"question","hint":"hint","sample_answer":"answer"}},{{"category":"Behavioral","question":"question","hint":"hint","sample_answer":"answer"}},{{"category":"HR","question":"question","hint":"hint","sample_answer":"answer"}}],"tips":["tip1","tip2","tip3"]}}"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a senior tech interviewer. Return ONLY valid JSON. No markdown. Be practical and realistic."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.6,
            max_tokens=1500
        )
        text = response.choices[0].message.content.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        return json.loads(text.strip())
