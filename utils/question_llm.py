import os
import json
import re

from dotenv import (
    load_dotenv
)

from groq import (
    Groq
)

load_dotenv()

client = Groq(
    api_key=os.getenv(
        "GROQ_API_KEY"
    )
)


def generate_questions(
    prompt,
    selected_chunks
):

    response = (
        client.chat.completions.create(
            model=
            "llama-3.3-70b-versatile",

            messages=[
                {
                    "role":
                    "system",

                    "content":
                    """
You are an expert university exam paper generator.

Return ONLY valid JSON.

Format:

[
    {
        "question":
        "What is AI?",

        "marks":
        2,

        "module":
        "MODULE_NAME",

        "chunk_id":
        13
    }
]

Rules:
- Generate exam-style questions.
- Include both 2-mark and 7-mark questions.
- Mention correct module.
- Include correct chunk_id.
- Use only provided context.
- Avoid duplicate questions.
- Return ONLY JSON.
"""
                },

                {
                    "role":
                    "user",

                    "content":
                    prompt
                }
            ],

            temperature=0.2
        )
    )

    questions_text = (
        response
        .choices[0]
        .message
        .content
    )

    print(
        "\nGroq Response:\n"
    )

    print(
        questions_text
    )

    questions_text = re.sub(
        r"```json|```",
        "",
        questions_text
    ).strip()

    start = (
        questions_text.find(
            "["
        )
    )

    end = (
        questions_text.rfind(
            "]"
        )
    )

    if (
        start == -1 or
        end == -1
    ):

        raise ValueError(
            "No JSON array found 😭"
        )

    questions_text = (
        questions_text[
            start:end + 1
        ]
    )

    try:

        questions = json.loads(
            questions_text
        )

    except Exception as e:

        print(
            "\nBROKEN JSON:\n"
        )

        print(
            questions_text
        )

        raise ValueError(
            f"JSON parsing failed 😭 {e}"
        )

    # FORCE EXACT COUNT

    two_mark_questions = []
    seven_mark_questions = []

    for q in questions:

        if q["marks"] == 2:

            two_mark_questions.append(
                q
            )

        elif q["marks"] == 7:

            seven_mark_questions.append(
                q
            )

    two_match = re.search(
        r"Generate exactly (\d+) two-mark",
        prompt
    )

    seven_match = re.search(
        r"Generate exactly (\d+) seven-mark",
        prompt
    )

    requested_two = int(
        two_match.group(1)
    )

    requested_seven = int(
        seven_match.group(1)
    )

    final_questions = (
        two_mark_questions[
            :requested_two
        ]
        +
        seven_mark_questions[
            :requested_seven
        ]
    )

    return final_questions