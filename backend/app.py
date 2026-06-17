
from flask import (
    Flask,
    render_template,
    request,
    send_file
)

from flask_cors import CORS

from ai.resume_generator import generate_resume
from ai.cover_letter_generator import generate_cover_letter
from resume_parser import extract_resume_text

from pdf_generator import create_pdf
from cover_letter_pdf import create_cover_letter_pdf
from ai.portfolio_generator import generate_portfolio

import joblib

app = Flask(__name__)
CORS(app)

# =====================================
# Load ML Model
# =====================================

model = joblib.load("models/role_model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")


# =====================================
# Landing Page
# =====================================

@app.route("/")
def landing():

    return render_template(
        "landing.html"
    )


# =====================================
# Resume Builder
# =====================================

@app.route("/resume", methods=["GET", "POST"])
def resume():

    generated_resume = ""
    predicted_role = ""
    pdf_file = None

    if request.method == "POST":

        try:

            # Personal Details

            name = request.form.get("name", "")
            email = request.form.get("email", "")
            phone = request.form.get("phone", "")
            linkedin = request.form.get("linkedin", "")
            github = request.form.get("github", "")

            # Education

            college = request.form.get("college", "")
            degree = request.form.get("degree", "")
            cgpa = request.form.get("cgpa", "")
            summary = request.form.get("summary", "")
            tools = request.form.get("tools", "")
            soft_skills = request.form.get("soft_skills", "")
            interests = request.form.get("interests", "")

            # Skills

            skills = request.form.get("skills", "")

            # Projects

            projects = request.form.get("projects", "")

            # Certifications

            certifications = request.form.get(
                "certifications",
                ""
            )

            # Achievements

            achievements = request.form.get(
                "achievements",
                ""
            )

            # Goal

            goal = request.form.get(
                "goal",
                ""
            )

            # =====================================
            # Role Prediction
            # =====================================

            try:

                if skills.strip():

                    skills_vector = vectorizer.transform(
                        [skills]
                    )

                    predicted_role = model.predict(
                        skills_vector
                    )[0]

                else:

                    predicted_role = "Not Available"

            except Exception:

                predicted_role = "Prediction Error"

            # =====================================
            # AI Resume Generation
            # =====================================

            generated_resume = generate_resume(
                name=name,
                email=email,
                phone=phone,
                linkedin=linkedin,
                github=github,
                college=college,
                degree=degree,
                cgpa=cgpa,
                summary=summary,
                skills=skills,
                tools=tools, 
                soft_skills=soft_skills, 
                interests=interests,
                projects=projects,
                certifications=certifications,
                achievements=achievements,
                goal=goal
            )

            # =====================================
            # PDF Generation
            # =====================================

            pdf_file = create_pdf(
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
                achievements
            )

        except Exception as e:

            generated_resume = (
                f"Error: {str(e)}"
            )

    return render_template(
        "resume.html",
        resume=generated_resume,
        role=predicted_role,
        pdf_file=pdf_file
    )


# =====================================
# Cover Letter Generator
# =====================================

@app.route("/cover-letter", methods=["GET", "POST"])
def cover_letter():

    generated_letter = ""
    pdf_file = None

    if request.method == "POST":

        try:

            name = request.form.get("name", "")
            email = request.form.get("email", "")
            phone = request.form.get("phone", "")
            company = request.form.get("company", "")
            role = request.form.get("role", "")
            skills = request.form.get("skills", "")

            generated_letter = generate_cover_letter(
                name,
                email,
                phone,
                company,
                role,
                skills
            )

            pdf_file = create_cover_letter_pdf(
                name,
                generated_letter
            )

        except Exception as e:

            generated_letter = (
                f"Error generating cover letter: {str(e)}"
            )

    return render_template(
        "cover_letter.html",
        letter=generated_letter,
        pdf_file=pdf_file
    )



# =====================================
# Download PDF
# =====================================

@app.route("/download/<filename>")
def download_file(filename):

    return send_file(
        filename,
        as_attachment=True
    )


# =====================================
# Test Route
# =====================================

@app.route("/test")
def test():

    skills = "Python SQL Power BI"

    skills_vector = vectorizer.transform(
        [skills]
    )

    role = model.predict(
        skills_vector
    )[0]

    return f"""
    <h1>Backend Working ✅</h1>

    <h2>Predicted Role:</h2>

    <p>{role}</p>
    """
@app.route("/portfolio", methods=["GET", "POST"])
def portfolio():

    generated_portfolio = ""

    if request.method == "POST":

        name = request.form.get("name", "")
        about = request.form.get("about", "")
        skills = request.form.get("skills", "")
        projects = request.form.get("projects", "")
        github = request.form.get("github", "")
        linkedin = request.form.get("linkedin", "")
        theme = request.form.get("theme", "Pastel")

        generated_portfolio = generate_portfolio(
            name,
            about,
            skills,
            projects,
            github,
            linkedin,
            theme
        )

    return render_template(
        "portfolio.html",
        portfolio=generated_portfolio
    )


@app.route("/ats-checker", methods=["GET", "POST"])
def ats_checker():

    score = None
    suggestions = []

    if request.method == "POST":

        uploaded_file = request.files.get(
            "resume"
        )

        if uploaded_file:

            text = extract_resume_text(
                uploaded_file
            )

            score = 100

            text = text.lower()

            if "python" not in text:
                score -= 10
                suggestions.append(
                    "Add Python skills"
                )

            if "project" not in text:
                score -= 15
                suggestions.append(
                    "Add project experience"
                )

            if "certification" not in text:
                score -= 10
                suggestions.append(
                    "Add certifications"
                )

            if "linkedin" not in text:
                score -= 5
                suggestions.append(
                    "Add LinkedIn profile"
                )

            if "github" not in text:
                score -= 5
                suggestions.append(
                    "Add GitHub profile"
                )

            if score < 0:
                score = 0

    return render_template(
        "ats_checker.html",
        score=score,
        suggestions=suggestions
    )


# =====================================
# Run App
# =====================================

if __name__ == "__main__":

    app.run(
        debug=True
    )

