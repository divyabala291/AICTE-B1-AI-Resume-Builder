
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)

from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)

from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors


def create_pdf(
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
):

    filename = f"{name.replace(' ', '_')}_resume.pdf"

    doc = SimpleDocTemplate(
        filename,
        rightMargin=40,
        leftMargin=40,
        topMargin=30,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()

    name_style = ParagraphStyle(
        "NameStyle",
        parent=styles["Title"],
        fontSize=20,
        alignment=TA_CENTER,
        textColor=colors.black
    )

    contact_style = ParagraphStyle(
        "ContactStyle",
        parent=styles["BodyText"],
        alignment=TA_CENTER,
        fontSize=10
    )

    section_style = ParagraphStyle(
        "SectionStyle",
        parent=styles["Heading2"],
        textColor=colors.black,
        fontSize=12,
        spaceBefore=8,
        spaceAfter=4
    )

    body_style = ParagraphStyle(
        "BodyStyle",
        parent=styles["BodyText"],
        fontSize=10,
        leading=16
    )

    story = []

    # =====================
    # HEADER
    # =====================

    story.append(
        Paragraph(
            name.upper(),
            name_style
        )
    )

    story.append(
        Paragraph(
            f"{email} | {phone}",
            contact_style
        )
    )

    story.append(
        Paragraph(
            f"{linkedin} | {github}",
            contact_style
        )
    )

    story.append(
        Spacer(1, 8)
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=0.7,
            color=colors.black
        )
    )

    story.append(
        Spacer(1, 10)
    )

    # =====================
    # PROFILE
    # =====================

    story.append(
        Paragraph(
            "PROFESSIONAL SUMMARY",
            section_style
        )
    )

    story.append(
        Paragraph(
            summary,
            body_style
        )
    )

    # =====================
    # EDUCATION
    # =====================

    story.append(
        Paragraph(
            "EDUCATION",
            section_style
        )
    )

    story.append(
        Paragraph(
            f"<b>{degree}</b><br/>{college}<br/>CGPA: {cgpa}",
            body_style
        )
    )

    # =====================
    # SKILLS
    # =====================

    story.append(
        Paragraph(
            "TECHNICAL SKILLS",
            section_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Programming Languages:</b> {skills}",
            body_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Tools:</b> {tools}",
            body_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Soft Skills:</b> {soft_skills}",
            body_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Areas of Interest:</b> {interests}",
            body_style
        )
    )

    # =====================
    # PROJECTS
    # =====================

    story.append(
        Paragraph(
            "PROJECTS",
            section_style
        )
    )

    story.append(
        Paragraph(
            projects.replace("\n", "<br/>"),
            body_style
        )
    )

    # =====================
    # CERTIFICATIONS
    # =====================

    story.append(
        Paragraph(
            "CERTIFICATIONS",
            section_style
        )
    )

    story.append(
        Paragraph(
            certifications.replace("\n", "<br/>"),
            body_style
        )
    )

    # =====================
    # ACHIEVEMENTS
    # =====================

    story.append(
        Paragraph(
            "ACHIEVEMENTS",
            section_style
        )
    )

    story.append(
        Paragraph(
            achievements.replace("\n", "<br/>"),
            body_style
        )
    )

    doc.build(story)

    return filename
