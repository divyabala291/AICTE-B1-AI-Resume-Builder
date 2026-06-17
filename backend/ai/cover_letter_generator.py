
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def generate_cover_letter(
    name,
    email,
    phone,
    company,
    role,
    skills
):

    prompt = f"""
Create a professional ATS-friendly cover letter.

Candidate Details:

Name: {name}
Email: {email}
Phone: {phone}

Company: {company}
Role: {role}

Skills:
{skills}

Requirements:

- Use the candidate details provided.
- Do NOT use placeholders.
- Maximum 2 professional paragraphs.
- Keep it concise and realistic.
- Mention the candidate's skills.
- Mention interest in the role.
- End with a professional closing.
- ATS-friendly.

Format:
Name
Email
Phone

Date

Hiring Manager
Company Name

Dear Hiring Manager,

Paragraph 1

Paragraph 2

Thank you for your time and consideration. I look forward to hearing from you.

Sincerely,
Candidate Name
"""

    try:

        response = client.chat.completions.create(

            model="openai/gpt-oss-120b:free",

            messages=[

                {
                    "role": "system",
                    "content": """
You are an expert HR recruiter.

Write concise, professional and realistic cover letters.

Maximum:
2 body paragraphs.

Avoid:
- Generic filler
- Fake addresses
- Placeholder text

Use only information provided by the user.
"""
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.6

        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Error generating cover letter: {str(e)}"
