import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def generate_portfolio(
    name,
    about,
    skills,
    projects,
    github,
    linkedin
):

    prompt = f"""
Generate a modern personal portfolio website.

Name: {name}
About: {about}
Skills: {skills}
Projects: {projects}
Github: {github}
LinkedIn: {linkedin}

Return complete HTML code only.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content