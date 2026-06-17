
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
    linkedin,
    theme
):

    prompt = f"""
Create a professional personal portfolio website.

Name:
{name}

About:
{about}

Skills:
{skills}

Projects:
{projects}

GitHub:
{github}

LinkedIn:
{linkedin}

Theme:
{theme}

Requirements:

- Modern and responsive design
- Hero section
- About section
- Skills section
- Projects section
- Contact section
- Professional appearance
- Use cards for projects
- Add buttons for GitHub and LinkedIn
- Smooth spacing and alignment

IMPORTANT:

Return COMPLETE HTML code.

Include:

<!DOCTYPE html>
<html>
<head>
<style>
...
</style>
</head>
<body>
...
</body>
</html>

Do not explain anything.
Return code only.
"""

    try:

        response = client.chat.completions.create(

            model="openai/gpt-oss-120b:free",

            messages=[

                {
                    "role": "system",
                    "content":
                    """
                    You are a professional frontend developer.

                    Create beautiful portfolio websites.

                    Use modern CSS.

                    Use sections:

                    Hero
                    About
                    Skills
                    Projects
                    Contact

                    Return only HTML code.
                    """
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.7,
            max_tokens=3000,

            extra_headers={
                "HTTP-Referer": "http://localhost:5000",
                "X-Title": "AI Portfolio Generator"
            }

        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Error generating portfolio: {str(e)}"
