from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib import (
    enums
)

from reportlab.lib.pagesizes import (
    A4
)

import json


def create_question_paper(
    university_name,
    exam_code,
    exam_name,
    subject_name,
    exam_time
):

    with open(
        "question_papers/generated_questions.json",
        "r",
        encoding="utf-8"
    ) as f:

        questions = json.load(f)

    pdf_path = (
        "generated_papers/"
        "question_paper.pdf"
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

    # -------------------------
    # STYLES
    # -------------------------

    heading_style = (
        styles["Heading1"]
    )

    heading_style.alignment = (
        enums.TA_CENTER
    )

    center_style = (
        styles["Heading2"]
    )

    center_style.alignment = (
        enums.TA_CENTER
    )

    normal_style = (
        styles["BodyText"]
    )

    normal_style.fontSize = 11
    normal_style.leading = 16

    module_style = (
        styles["Heading3"]
    )

    module_style.alignment = (
        enums.TA_CENTER
    )

    story = []

    # -------------------------
    # HEADER
    # -------------------------

    story.append(
        Paragraph(
            f"<b>{university_name.upper()}</b>",
            heading_style
        )
    )

    story.append(
        Paragraph(
            f"<b>{exam_name}</b>",
            center_style
        )
    )

    story.append(
        Paragraph(
            f"<b>{subject_name}</b>",
            center_style
        )
    )

    story.append(
        Spacer(1, 10)
    )

    header_table = Table(
        [
            [
                f"Exam Code: {exam_code}",
                f"Time: {exam_time}"
            ]
        ],
        colWidths=[
            250,
            250
        ]
    )

    header_table.setStyle(
        TableStyle(
            [
                (
                    "ALIGN",
                    (0, 0),
                    (0, 0),
                    "LEFT"
                ),

                (
                    "ALIGN",
                    (1, 0),
                    (1, 0),
                    "RIGHT"
                )
            ]
        )
    )

    story.append(
        header_table
    )

    story.append(
        Spacer(1, 20)
    )

    # -------------------------
    # SPLIT QUESTIONS
    # -------------------------

    two_mark = []
    seven_mark = []

    for q in questions:

        if q["marks"] == 2:

            two_mark.append(q)

        elif q["marks"] == 7:

            seven_mark.append(q)

    # -------------------------
    # PART A
    # -------------------------

    story.append(
        Paragraph(
            "<b>PART - A</b>",
            center_style
        )
    )

    story.append(
        Paragraph(
            "Answer All Questions",
            center_style
        )
    )

    story.append(
        Paragraph(
            f"<b>{len(two_mark)} × 2 = "
            f"{len(two_mark) * 2} Marks</b>",
            center_style
        )
    )

    story.append(
        Spacer(1, 15)
    )

    for i, q in enumerate(
        two_mark,
        start=1
    ):

        table = Table(
            [
                [
                    Paragraph(
                        f"{i}) {q['question']}",
                        normal_style
                    ),

                    Paragraph(
                        "2 Marks",
                        normal_style
                    )
                ]
            ],

            colWidths=[
                460,
                70
            ]
        )

        table.setStyle(
            TableStyle(
                [
                    (
                        "VALIGN",
                        (0, 0),
                        (-1, -1),
                        "TOP"
                    ),

                    (
                        "ALIGN",
                        (1, 0),
                        (1, -1),
                        "RIGHT"
                    )
                ]
            )
        )

        story.append(table)

        story.append(
            Spacer(1, 5)
        )

    story.append(
        Spacer(1, 20)
    )

    # -------------------------
    # PART B
    # -------------------------

    total_pairs = (
        len(seven_mark) // 2
    )

    total_marks = (
        total_pairs * 7
    )

    story.append(
        Paragraph(
            "<b>PART - B</b>",
            center_style
        )
    )

    story.append(
        Paragraph(
            "Answer One Question from Each Module",
            center_style
        )
    )

    story.append(
        Paragraph(
            f"<b>{total_pairs} × 7 = "
            f"{total_marks} Marks</b>",
            center_style
        )
    )

    story.append(
        Spacer(1, 25)
    )

    q_number = 11
    module_number = 1

    # Every 4 questions = 1 module
    for i in range(
        0,
        len(seven_mark),
        4
    ):

        story.append(
            Paragraph(
                f"<b>MODULE - "
                f"{module_number}</b>",
                module_style
            )
        )

        story.append(
            Spacer(1, 12)
        )

        module_questions = (
            seven_mark[i:i+4]
        )

        # -------------------------
        # First pair
        # -------------------------

        if len(module_questions) >= 2:

            q1 = module_questions[0]
            q2 = module_questions[1]

            for label, q in zip(
                ["a", "b"],
                [q1, q2]
            ):

                prefix = (
                    f"{q_number}) "
                    if label == "a"
                    else "    "
                )

                table = Table(
                    [
                        [
                            Paragraph(
                                f"{prefix}"
                                f"{label}) "
                                f"{q['question']}",
                                normal_style
                            ),

                            Paragraph(
                                "7 Marks",
                                normal_style
                            )
                        ]
                    ],

                    colWidths=[
                        460,
                        70
                    ]
                )

                table.setStyle(
                    TableStyle(
                        [
                            (
                                "VALIGN",
                                (0, 0),
                                (-1, -1),
                                "TOP"
                            ),

                            (
                                "ALIGN",
                                (1, 0),
                                (1, -1),
                                "RIGHT"
                            )
                        ]
                    )
                )

                story.append(table)

                story.append(
                    Spacer(1, 5)
                )

        story.append(
            Spacer(1, 8)
        )

        story.append(
            Paragraph(
                "<b>(OR)</b>",
                center_style
            )
        )

        story.append(
            Spacer(1, 8)
        )

        q_number += 1

        # -------------------------
        # Second pair
        # -------------------------

        if len(module_questions) >= 4:

            q3 = module_questions[2]
            q4 = module_questions[3]

            for label, q in zip(
                ["a", "b"],
                [q3, q4]
            ):

                prefix = (
                    f"{q_number}) "
                    if label == "a"
                    else "    "
                )

                table = Table(
                    [
                        [
                            Paragraph(
                                f"{prefix}"
                                f"{label}) "
                                f"{q['question']}",
                                normal_style
                            ),

                            Paragraph(
                                "7 Marks",
                                normal_style
                            )
                        ]
                    ],

                    colWidths=[
                        460,
                        70
                    ]
                )

                table.setStyle(
                    TableStyle(
                        [
                            (
                                "VALIGN",
                                (0, 0),
                                (-1, -1),
                                "TOP"
                            ),

                            (
                                "ALIGN",
                                (1, 0),
                                (1, -1),
                                "RIGHT"
                            )
                        ]
                    )
                )

                story.append(table)

                story.append(
                    Spacer(1, 5)
                )

        story.append(
            Spacer(1, 20)
        )

        q_number += 1
        module_number += 1

    doc.build(story)

    return pdf_path