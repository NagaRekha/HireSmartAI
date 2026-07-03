import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

print("API Key Loaded:", os.getenv("GEMINI_API_KEY"))

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def extract_resume_details(resume_text):

    prompt = f"""
You are an expert Technical Recruiter and Resume Parser.

Your job is to extract ONLY professional employment and recruiter-relevant information.

IMPORTANT RULES:

1. Include ONLY full-time professional work experience.
2. DO NOT include:
   - Academic projects
   - University projects
   - PhD research
   - M.Tech/B.Tech projects
   - Thesis work
   - Publications
   - Training projects
   - Personal projects
3. If the same company appears multiple times because of different projects or responsibilities, merge it into ONE company entry.
4. Dates MUST always be returned in YYYY-MM format.
   Example:
   "2021-09"
   "2025-01"
5. If the candidate is currently working, use:
   "Present"
6. Extract only technical skills that the candidate has actually worked on.
7. Ignore soft skills unless they are explicitly required.
8. Return ONLY valid JSON. Do not include markdown or explanations.

Return this JSON format exactly:

{{
  "candidate_name": "",
  "email": "",
  "phone": "",
  "location": "",

  "companies": [
    {{
      "company": "",
      "designation": "",
      "start_date": "",
      "end_date": ""
    }}
  ],

  "education": [
    {{
      "degree": "",
      "college": "",
      "year": ""
    }}
  ],

  "skills": []
}}

Resume:

{resume_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text

    text = text.replace("```json", "")
    text = text.replace("```", "")

    return json.loads(text)