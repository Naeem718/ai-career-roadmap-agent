"""Salary Agent - Provides realistic market salary data."""
from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0)


class SalaryAgent:
    def generate(self, intake_data: dict) -> dict:
        prompt = f"""Provide realistic 2024-2025 salary data for {intake_data['interest']} roles in Pakistan and remote/international markets.

Rules:
- Use realistic salary ranges (not inflated)
- Pakistan salaries in PKR monthly
- Remote salaries in USD monthly
- Include real companies that hire in Pakistan
- Market trend should be factual

Return ONLY valid JSON:
{{"roles":[{{"title":"Junior role","experience":"0-1 years","pakistan_salary":"60,000 - 120,000 PKR/month","remote_salary":"$500 - $1,200/month","freelance_rate":"$10-20/hour","top_companies":["Company1","Company2","Company3"]}},{{"title":"Mid-level role","experience":"2-4 years","pakistan_salary":"150,000 - 350,000 PKR/month","remote_salary":"$2,000 - $4,000/month","freelance_rate":"$25-50/hour","top_companies":["Company1","Company2","Company3"]}},{{"title":"Senior role","experience":"5+ years","pakistan_salary":"400,000 - 800,000 PKR/month","remote_salary":"$5,000 - $10,000/month","freelance_rate":"$50-100/hour","top_companies":["Company1","Company2","Company3"]}}],"market_trend":"One factual sentence about job market growth","top_skills_for_salary":["skill1","skill2","skill3","skill4","skill5"]}}"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a career market analyst. Return ONLY valid JSON. Be realistic with salary data. No markdown."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            max_tokens=1000
        )
        text = response.choices[0].message.content.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        return json.loads(text.strip())
