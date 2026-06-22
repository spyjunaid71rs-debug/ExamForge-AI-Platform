import json

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.enums import (
    TA_CENTER
)


def create_student_answer_pdf():

    with open(
        "student_answers/student_answers.json",
        "r",
        encoding="utf-8"
    ) as f:

        data = json.load(f)

    pdf_path = (
        "generated_papers/"
        "student_answer_sheet.pdf"
    )

    doc = SimpleDocTemplate(
        pdf_path
    )

    styles = (
        getSampleStyleSheet()
    )

    title_style = (
        styles["Heading1"]
    )

    title_style.alignment = (
        TA_CENTER
    )

    center_style = (
        styles["Heading2"]
    )

    center_style.alignment = (
        TA_CENTER
    )

    story = []

    # ------------------
    # HEADER
    # ------------------

    story.append(
        Paragraph(
            "MOHAN BABU UNIVERSITY",
            title_style
        )
    )

    story.append(
        Paragraph(
            "STUDENT ANSWER SHEET",
            center_style
        )
    )

    story.append(
        Spacer(1, 20)
    )

    story.append(
        Paragraph(
            f"<b>Student Name:</b> "
            f"{data['student_name']}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Roll Number:</b> "
            f"{data['roll_no']}",
            styles["Normal"]
        )
    )

    story.append(
        Spacer(1, 20)
    )

    # ------------------
    # PART A
    # ------------------

    story.append(
        Paragraph(
            "PART - A",
            center_style
        )
    )

    story.append(
        Paragraph(
            "2 MARK QUESTIONS",
            center_style
        )
    )

    story.append(
        Spacer(1, 15)
    )

    for q in data[
        "two_mark_answers"
    ]:

        story.append(
            Paragraph(
                f"<b>{q['question_no']}) "
                f"{q['question']}</b>",
                styles["Normal"]
            )
        )

        story.append(
            Spacer(1, 5)
        )

        story.append(
            Paragraph(
                "<b>Answer:</b>",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                q["answer"],
                styles["Normal"]
            )
        )

        story.append(
            Spacer(1, 15)
        )

    # ------------------
    # PART B
    # ------------------

    story.append(
        PageBreak()
    )

    story.append(
        Paragraph(
            "PART - B",
            center_style
        )
    )

    story.append(
        Paragraph(
            "7 MARK QUESTIONS",
            center_style
        )
    )

    story.append(
        Spacer(1, 15)
    )

    for q in data[
        "seven_mark_answers"
    ]:

        story.append(
            Paragraph(
                f"<b>{q['question_no']}) "
                f"{q['question']}</b>",
                styles["Normal"]
            )
        )

        story.append(
            Spacer(1, 5)
        )

        story.append(
            Paragraph(
                "<b>Answer:</b>",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                q["answer"],
                styles["Normal"]
            )
        )

        story.append(
            Spacer(1, 20)
        )

    doc.build(
        story
    )

    return pdf_path