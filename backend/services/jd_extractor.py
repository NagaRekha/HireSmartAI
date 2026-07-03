import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_jd_details(jd_text):

    prompt = f"""
You are an HR expert.

Extract the Job Description.

Return ONLY valid JSON.

{{
    "job_title":"",
    "experience_required":"",
    "mandatory_skills":[],
    "good_to_have":[],
    "education":"",
    "location":""
}}

Job Description:

{jd_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text

    text = text.replace("```json", "")
    text = text.replace("```", "")

    return json.loads(text)