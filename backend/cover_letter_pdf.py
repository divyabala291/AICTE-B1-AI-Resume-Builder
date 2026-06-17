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


def create_cover_letter_pdf(name, letter):

    filename = f"{name.replace(' ', '_')}_cover_letter.pdf"

    doc = SimpleDocTemplate(
        filename,
        rightMargin=50,
        leftMargin=50,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CoverLetterTitle",
        parent=styles["Heading2"],
        fontSize=18,
        alignment=TA_CENTER,
        textColor=colors.black,
        spaceAfter=10,
    )

    body_style = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontSize=11,
        leading=22
    )

    story = []

    # ==========================
    # COVER LETTER TITLE
    # ==========================

    story.append(
        Paragraph(
            "COVER LETTER",
            title_style
        )
    )

    story.append(
        Spacer(1, 10)
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.grey
        )
    )

    story.append(
        Spacer(1, 20)
    )

    # ==========================
    # CLEAN AI OUTPUT
    # ==========================

    letter = (
        letter.replace("–", "-")
              .replace("—", "-")
              .replace("•", "-")
              .replace("■", "")
    )

    # Remove all unsupported unicode
    letter = (
        letter.encode(
            "ascii",
            "ignore"
        ).decode("ascii")
    )

    # ==========================
    # ADD CONTENT
    # ==========================

    paragraphs = letter.split("\n\n")

    for para in paragraphs:

        para = para.strip()

        if para:

            para = para.replace(
                "\n",
                "<br/>"
            )

            story.append(
                Paragraph(
                    para,
                    body_style
                )
            )

            story.append(
                Spacer(1, 12)
            )

    # ==========================
    # BUILD PDF
    # ==========================

    doc.build(story)

    return filename