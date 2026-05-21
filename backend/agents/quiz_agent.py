from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0)


class QuizAgent:
    def generate(self, intake_data: dict) -> dict:
        prompt = f"""Create 5 multiple choice quiz questions to assess someone's knowledge in {intake_data['interest']}.

Return ONLY valid JSON:
{{"questions": [{{"id": 1, "question": "question text", "options": ["A) option1", "B) option2", "C) option3", "D) option4"], "correct": "A", "explanation": "why this is correct"}}, {{"id": 2, "question": "question text", "options": ["A) option1", "B) option2", "C) option3", "D) option4"], "correct": "B", "explanation": "why this is correct"}}, {{"id": 3, "question": "question text", "options": ["A) option1", "B) option2", "C) option3", "D) option4"], "correct": "C", "explanation": "why this is correct"}}, {{"id": 4, "question": "question text", "options": ["A) option1", "B) option2", "C) option3", "D) option4"], "correct": "A", "explanation": "why this is correct"}}, {{"id": 5, "question": "question text", "options": ["A) option1", "B) option2", "C) option3", "D) option4"], "correct": "D", "explanation": "why this is correct"}}]}}"""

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
