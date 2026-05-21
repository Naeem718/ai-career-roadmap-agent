"""
Resource Agent - Curates learning resources with real clickable URLs.
"""
from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0)


class ResourceAgent:
    def curate(self, intake_data: dict) -> dict:
        prompt = f"""Suggest the best real learning resources for {intake_data['interest']} at {intake_data['level']} level.

Use REAL platform URLs:
- YouTube: https://www.youtube.com/results?search_query=topic+keywords
- Coursera: https://www.coursera.org/search?query=topic
- freeCodeCamp: https://www.freecodecamp.org/learn
- Udemy: https://www.udemy.com/courses/search/?q=topic
- Google Certs: https://grow.google/certificates/
- AWS Certs: https://aws.amazon.com/certification/
- Microsoft Learn: https://learn.microsoft.com/

Return ONLY valid JSON (no markdown):
{{"free_resources": [{{"name": "real course name", "platform": "YouTube", "duration": "10 hours", "url": "https://www.youtube.com/results?search_query=relevant+topic"}}, {{"name": "real course name", "platform": "freeCodeCamp", "duration": "20 hours", "url": "https://www.freecodecamp.org/learn"}}, {{"name": "real course name", "platform": "Coursera", "duration": "15 hours", "url": "https://www.coursera.org/search?query=relevant+topic"}}, {{"name": "real course name", "platform": "Udemy", "duration": "12 hours", "url": "https://www.udemy.com/courses/search/?q=relevant+topic"}}], "certifications": [{{"name": "cert name", "provider": "Google", "cost": "Free", "level": "Beginner", "url": "https://grow.google/certificates/"}}, {{"name": "cert name", "provider": "Microsoft", "cost": "Free", "level": "Intermediate", "url": "https://learn.microsoft.com/"}}, {{"name": "cert name", "provider": "AWS", "cost": "Paid", "level": "Advanced", "url": "https://aws.amazon.com/certification/"}}]}}"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert assistant. Return valid JSON only. No markdown, no backticks. Include real working URLs."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1200
        )
        return json.loads(response.choices[0].message.content.strip())
