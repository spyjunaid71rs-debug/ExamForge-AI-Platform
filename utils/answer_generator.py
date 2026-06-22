import json
import os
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


def safe_json_parse(text):

    text = re.sub(
        r"```json|```",
        "",
        text
    ).strip()

    start = text.find("[")
    end = text.rfind("]")

    if (
        start == -1
        or
        end == -1
    ):

        print(
            "\nNO JSON FOUND 😭\n"
        )

        print(text)

        return []

    text = text[
        start:end + 1
    ]

    try:

        return json.loads(
            text
        )

    except Exception as e:

        print(
            "\nBROKEN ANSWER JSON 😭\n"
        )

        print(e)

        # -------------------------
        # FIX INVALID NEWLINES
        # -------------------------

        text = re.sub(
            r'(?<!\\)\n',
            r'\\n',
            text
        )

        text = text.replace(
            '\t',
            ' '
        )

        try:

            return json.loads(
                text
            )

        except Exception:

            print(
                "\nSTILL BROKEN 😭\n"
            )

            print(text)

            return []

def generate_answers():

    with open(
        "question_papers/generated_questions.json",
        "r",
        encoding="utf-8"
    ) as f:

        questions = json.load(
            f
        )

    two_mark_questions = []
    seven_mark_questions = []

    # -------------------------
    # GROUP QUESTIONS
    # -------------------------

    for question_data in questions:

        question = (
            question_data[
                "question"
            ]
        )

        module = (
            question_data[
                "module"
            ]
        )

        chunk_id = (
            question_data[
                "chunk_id"
            ]
        )

        marks = (
            question_data[
                "marks"
            ]
        )

        module_file = (
            f"generated/"
            f"{module}_chunks.json"
        )

        if not os.path.exists(
            module_file
        ):

            continue

        with open(
            module_file,
            "r",
            encoding="utf-8"
        ) as f:

            chunks = json.load(
                f
            )

        relevant_text = ""

        # -------------------------
        # chunk-1, chunk, chunk+1
        # -------------------------

        for chunk in chunks:

            if chunk[
                "chunk_id"
            ] in [
                chunk_id - 1,
                chunk_id,
                chunk_id + 1
            ]:

                relevant_text += (
                    chunk["text"][:800]
                    + "\n\n"
                )

        question_info = {
            "question":
            question,

            "module":
            module,

            "chunk_id":
            chunk_id,

            "marks":
            marks,

            "context":
            relevant_text
        }

        if marks == 2:

            two_mark_questions.append(
                question_info
            )

        elif marks == 7:

            seven_mark_questions.append(
                question_info
            )

    answers = []

    # -------------------------
    # 2 MARK ANSWERS
    # -------------------------

    if len(
        two_mark_questions
    ) > 0:

        prompt_2 = """
Answer ALL questions.

Return ONLY valid JSON.

Format:

[
    {
        "question":
        "Question here",

        "answer":
        "Answer here"
    }
]

Rules:
- Keep answers short.
- Maximum 3–5 lines.
- Direct answer only.
- Use only given context.
"""

        for i, q in enumerate(
            two_mark_questions
        ):

            prompt_2 += f"""

Question {i+1}:
{q["question"]}

Context:
{q["context"]}
"""

        response = (
            client.chat.completions.create(
                model=
                "llama-3.1-8b-instant",

                messages=[
                    {
                        "role":
                        "user",

                        "content":
                        prompt_2
                    }
                ],

                temperature=0.3
            )
        )

        text = (
            response
            .choices[0]
            .message
            .content
        )

        print(
            "\n2 MARK RESPONSE:\n"
        )

        print(text)

        generated_answers = (
            safe_json_parse(
                text
            )
        )

        for q, a in zip(
            two_mark_questions,
            generated_answers
        ):

            answers.append(
                {
                    "question":
                    q["question"],

                    "answer":
                    a.get(
                        "answer",
                        "No answer generated"
                    ),

                    "marks":
                    q["marks"],

                    "module":
                    q["module"],

                    "chunk_id":
                    q["chunk_id"]
                }
            )

    # -------------------------
    # 7 MARK ANSWERS
    # -------------------------

    if len(
        seven_mark_questions
    ) > 0:

        prompt_7 = """
Answer ALL questions.

Return ONLY valid JSON.

STRICT FORMAT:

[
    {
        "question":
        "Question here",

        "answer":
        "Answer here"
    }
]

VERY IMPORTANT RULES:
- Write answers in UNIVERSITY EXAM STYLE.
- Make answer neat and readable.
- Use proper headings.
- Use bullet points.
- Medium length answer.
- Do NOT make one huge paragraph.
- Do NOT write too short.
- Use only given context.

STRICT STRUCTURE:

Introduction:
Short introduction or definition.

Main Explanation:
• Point 1
• Point 2
• Point 3
• Point 4

Advantages / Applications:
• Advantage 1
• Advantage 2

Conclusion:
Short final statement.

IMPORTANT:
- Keep headings exactly:
  Introduction:
  Main Explanation:
  Advantages / Applications:
  Conclusion:

- Return answer as ONE STRING.
- Use \\n for new line.
- Do NOT break JSON.
- No markdown.
- No extra text outside JSON.
"""
        for i, q in enumerate(
            seven_mark_questions
        ):

            prompt_7 += f"""

Question {i+1}:
{q["question"]}

Context:
{q["context"]}
"""

        response = (
            client.chat.completions.create(
                model=
                "llama-3.3-70b-versatile",

                messages=[
                    {
                        "role":
                        "user",

                        "content":
                        prompt_7
                    }
                ],

                temperature=0.3
            )
        )

        text = (
            response
            .choices[0]
            .message
            .content
        )

        print(
            "\n7 MARK RESPONSE:\n"
        )

        print(text)

        generated_answers = (
            safe_json_parse(
                text
            )
        )

        for q, a in zip(
            seven_mark_questions,
            generated_answers
        ):

            answers.append(
                {
                    "question":
                    q["question"],

                    "answer":
                    a.get(
                        "answer",
                        "No answer generated"
                    ),

                    "marks":
                    q["marks"],

                    "module":
                    q["module"],

                    "chunk_id":
                    q["chunk_id"]
                }
            )

    return answers