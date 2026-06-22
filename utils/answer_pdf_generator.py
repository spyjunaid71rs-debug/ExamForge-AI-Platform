from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.pagesizes import (
    A4
)

from reportlab.lib import (
    enums
)

import json


def create_answer_pdf():

    with open(
    "answers/generated_answers.json",
    "r",
    encoding="utf-8"
) as f:

        data = json.load(f)

    answers = data[
        "answers"
    ]

    pdf_path = (
        "generated_papers/"
        "answer_paper.pdf"
    )

    doc = (
        SimpleDocTemplate(
            pdf_path,

            pagesize=A4,

            topMargin=30,
            bottomMargin=30,

            leftMargin=40,
            rightMargin=40
        )
    )

    styles = (
        getSampleStyleSheet()
    )

    heading_style = (
        styles["Heading1"]
    )

    heading_style.alignment = (
        enums.TA_CENTER
    )

    question_style = (
        styles["BodyText"]
    )

    question_style.fontSize = 11
    question_style.leading = 18

    answer_style = (
        styles["BodyText"]
    )

    answer_style.fontSize = 11
    answer_style.leading = 18

    story = []

    # -------------------------
    # TITLE
    # -------------------------

    story.append(
        Paragraph(
            "<b>ANSWER KEY</b>",
            heading_style
        )
    )

    story.append(
        Spacer(1, 20)
    )

    # -------------------------
    # NUMBERING
    # -------------------------

    two_count = 1
    seven_count = 11
    letter = "a"

    for item in answers:

        question = (
            item["question"]
        )

        answer = (
            item["answer"]
        )

        marks = (
            item["marks"]
        )

        # ---------------------
        # QUESTION NUMBER
        # ---------------------

        if marks == 2:

            q_no = (
                f"{two_count})"
            )

            two_count += 1

        else:

            q_no = (
                f"{seven_count}) "
                f"{letter})"
            )

            if letter == "a":

                letter = "b"

            else:

                letter = "a"
                seven_count += 1

        # ---------------------
        # QUESTION
        # ---------------------

        story.append(
            Paragraph(
                f"<b>{q_no} "
                f"{question}</b>",
                question_style
            )
        )

        story.append(
            Spacer(1, 5)
        )

        # ---------------------
        # ANSWER
        # ---------------------

        answer = (
            answer
            .replace(
                "\n",
                "<br/>"
            )
        )

        story.append(
            Paragraph(
                "<b>Answer:</b>",
                answer_style
            )
        )

        story.append(
            Paragraph(
                answer,
                answer_style
            )
        )

        story.append(
            Spacer(1, 18)
        )

    doc.build(
        story
    )

    return pdf_path