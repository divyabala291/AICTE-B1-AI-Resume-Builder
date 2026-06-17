
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_resume(
    name,
    email,
    phone,
    linkedin,
    github,
    college,
    degree,
    cgpa,
    summary,
    skills,
    tools,
    soft_skills,
    interests,
    projects,
    certifications,
    achievements,
    goal
):

    prompt = f"""
You are a professional ATS resume writer.

Improve the following resume information.

Name: {name}

Education:
College: {college}
Degree: {degree}
CGPA: {cgpa}

Professional Summary:
{summary}

Skills:
{skills}

Tools:
{tools}

Soft Skills:
{soft_skills}

Areas of Interest:
{interests}

Projects:
{projects}

Certifications:
{certifications}

Achievements:
{achievements}

Career Goal:
{goal}

Requirements:

1. Create a professional ATS-friendly resume.
2. Improve grammar and wording.
3. Do NOT invent information.
4. Use only information provided.
5. Improve project descriptions.
6. Improve achievement statements.
7. Return clean text only.

Format:

PROFESSIONAL SUMMARY

TECHNICAL SKILLS

PROJECTS

CERTIFICATIONS

ACHIEVEMENTS
"""

    try:

        response = client.chat.completions.create(

            model="openai/gpt-oss-120b:free",

            messages=[

                {
                    "role": "system",
                    "content":
                    "You are an expert ATS resume writer."
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.4,
            max_tokens=1500,

            extra_headers={
                "HTTP-Referer": "http://localhost:5000",
                "X-Title": "AI Resume Builder"
            }

        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Error generating resume: {str(e)}"