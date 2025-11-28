import os
from typing import Optional
import google.generativeai as genai

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("Missing GEMINI_API_KEY environment variable!")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def build_prompt(name: Optional[str], experience_level: str, target_role: str, career_goal: str) -> str:
    display_name = name if name and name.strip() else "The student"

    return f"""
You are an AI Career Mentor. Create a practical and structured CAREER ROADMAP.

Student details:
- Name: {display_name}
- Experience Level: {experience_level}
- Target Role: {target_role}
- Career Goal: {career_goal}

Organize response into:

1. Introduction (2–3 sentences)
2. Skill Roadmap (Beginner → Advanced)
3. Tools & Technologies
4. Project Ideas (3–5)
5. Timeline (Months 0–3, 3–6, 6–12)
6. Motivation Section

Follow clear markdown formatting.
"""


def generate_career_roadmap(name, experience_level, target_role, career_goal) -> str:
    try:
        response = model.generate_content(
            build_prompt(name, experience_level, target_role, career_goal)
        )
        return response.text.strip()
    except Exception as e:
        return f"Error generating roadmap: {str(e)}"
