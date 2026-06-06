from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("Gfapi"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


class BrochureGenerator:

    def generate(self, website_content: str) -> str:

        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert marketing copywriter. "
                        "Create professional brochures from website content."
                    )
                },
                {
                    "role": "user",
                    "content": f"""
Generate a professional company brochure.

Sections:
1. Company Overview
2. Products & Services
3. Key Strengths
4. Contact Information
5. Why Choose Us

Website Content:

{website_content}
"""
                }
            ],
            temperature=0.7
        )

        return response.choices[0].message.content