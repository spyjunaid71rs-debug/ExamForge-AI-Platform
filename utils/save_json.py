import json
import os

def save_questions(
    questions
):

    save_folder = (
        "question_papers"
    )

    os.makedirs(
        save_folder,
        exist_ok=True
    )

    file_path = os.path.join(
        save_folder,
        "generated_questions.json"
    )

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            questions,
            f,
            indent=4,
            ensure_ascii=False
        )

    print(
        "Questions saved 😤"
    )

def save_answers(
    answers
):

    save_folder = (
        "answers"
    )

    os.makedirs(
        save_folder,
        exist_ok=True
    )

    file_path = os.path.join(
        save_folder,
        "generated_answers.json"
    )

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            {
                "answers":
                answers
            },
            f,
            indent=4,
            ensure_ascii=False
        )

    print(
        "Answers saved 😤"
    )