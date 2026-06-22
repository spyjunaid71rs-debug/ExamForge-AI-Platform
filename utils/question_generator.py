import os
import json
import random
import re


def clean_text(text):

    text = re.sub(
        r"\d{2}-\d{2}-\d{4}",
        "",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    remove_words = [
        "Contd…",
        "Contd...",
        "Page",
        "page"
    ]

    for word in remove_words:

        text = text.replace(
            word,
            ""
        )

    return text.strip()


def load_chunks():

    generated_folder = "generated"

    module_chunks = {}

    for file in os.listdir(
        generated_folder
    ):

        if file.endswith(
            ".json"
        ):

            file_path = os.path.join(
                generated_folder,
                file
            )

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as f:

                chunks = json.load(
                    f
                )

            module_name = (
                os.path.splitext(
                    file
                )[0]
            )

            module_chunks[
                module_name
            ] = chunks

    return module_chunks


def select_chunks(
    module_chunks,
    two_marks,
    seven_marks
):

    total_questions = (
        two_marks +
        seven_marks
    )

    # HALF OF TOTAL QUESTIONS
    chunks_needed = max(
        4,
        total_questions // 2
    )

    selected_chunks = []

    module_names = list(
        module_chunks.keys()
    )

    while len(
        selected_chunks
    ) < chunks_needed:

        random_module = (
            random.choice(
                module_names
            )
        )

        valid_chunks = []

        for chunk in module_chunks[
            random_module
        ]:

            if (
                len(
                    chunk[
                        "text"
                    ].split()
                )
                > 50
            ):

                valid_chunks.append(
                    chunk
                )

        if len(
            valid_chunks
        ) == 0:

            continue

        random_chunk = (
            random.choice(
                valid_chunks
            )
        )

        if (
            random_chunk
            not in
            selected_chunks
        ):

            selected_chunks.append(
                random_chunk
            )

    return selected_chunks


def create_prompt(
    selected_chunks,
    two_marks,
    seven_marks
):

    context = ""

    for chunk in selected_chunks:

        cleaned_text = clean_text(
            chunk["text"]
        )

        context += (
            f"\nModule: "
            f"{chunk['module']}\n"
            f"Chunk ID: "
            f"{chunk['chunk_id']}\n"
            f"Content:\n"
            f"{cleaned_text[:1200]}\n"
        )

    prompt = f"""
Generate a university-style question paper.

Rules:

1. Generate exactly {two_marks} two-mark questions.
2. Generate exactly {seven_marks} seven-mark questions.
3. DO NOT generate extra questions.
4. Total questions must be exactly:
{two_marks + seven_marks}
5. Mention correct module.
6. Include correct chunk_id.
7. Use only provided context.
8. Avoid duplicate questions.
9. 2-mark questions should be short conceptual questions.
10. 7-mark questions should be descriptive and exam style.
11. Avoid:
    - syllabus
    - objectives
    - module overview
    - course description
12. Focus on:
    - concepts
    - methods
    - algorithms
    - comparisons
    - applications

Return ONLY valid JSON.

Context:
{context}
"""

    return prompt