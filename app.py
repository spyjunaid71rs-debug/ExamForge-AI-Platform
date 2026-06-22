from fastapi import (
    FastAPI,
    UploadFile,
    File
)

from fastapi.middleware.cors import (
    CORSMiddleware
)

from fastapi.responses import (
    FileResponse
)

from pydantic import (
    BaseModel
)

from typing import List
import shutil
import os
import json

from utils.pdf_extractor import (
    extract_text_from_pdf
)

from utils.chunking import (
    create_chunks
)

from utils.vector_store import (
    create_vector_store
)

from utils.cleanup import (
    clear_old_data
)

from utils.question_generator import (
    load_chunks,
    select_chunks,
    create_prompt
)

from utils.question_llm import (
    generate_questions
)

from utils.answer_generator import (
    generate_answers
)

from utils.save_json import (
    save_questions,
    save_answers
)

from utils.pdf_generator import (
    create_question_paper
)

from utils.answer_pdf_generator import (
    create_answer_pdf
)

from utils.student_answer_pdf_generator import (
    create_student_answer_pdf
)


from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/")
async def home():

    return FileResponse(
        "frontend/index.html"
    )


# -------------------------
# CORS FIX
# -------------------------

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "*"
    ],

    allow_credentials=True,

    allow_methods=[
        "*"
    ],

    allow_headers=[
        "*"
    ]
)


UPLOAD_FOLDER = "uploads"
GENERATED_FOLDER = "generated"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

os.makedirs(
    GENERATED_FOLDER,
    exist_ok=True
)

os.makedirs(
    "generated_papers",
    exist_ok=True
)


# -------------------------
# REQUEST MODELS
# -------------------------

class QuestionRequest(
    BaseModel
):

    two_marks: int
    seven_marks: int


class ExamDetails(
    BaseModel
):

    university_name: str
    exam_code: str
    exam_name: str
    subject_name: str
    exam_time: str


# -------------------------
# HOME
# -------------------------




# @app.get("/")
# def home():

#     return {
#         "message":
#         "Exam AI Backend Running 😤"
#     }


@app.get("/style.css")
async def style():

    return FileResponse(
        "frontend/style.css"
    )


@app.get("/script.js")
async def script():

    return FileResponse(
        "frontend/script.js"
    )


# -------------------------
# UPLOAD PDFS
# -------------------------

@app.post("/upload/")
async def upload(
    files: List[
        UploadFile
    ] = File(...)
):

    clear_old_data()

    all_chunks = []

    for file in files:

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        with open(
            file_path,
            "wb"
        ) as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        extracted_text = (
            extract_text_from_pdf(
                file_path
            )
        )

        module_name = (
            os.path.splitext(
                file.filename
            )[0]
        )

        chunks = create_chunks(
            extracted_text,
            module_name
        )

        all_chunks.extend(
            chunks
        )

        json_path = os.path.join(
            GENERATED_FOLDER,
            f"{module_name}_chunks.json"
        )

        with open(
            json_path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                chunks,
                f,
                indent=4,
                ensure_ascii=False
            )

    total_vectors = (
        create_vector_store(
            all_chunks
        )
    )

    return {
        "message":
        "All PDFs processed successfully 😤",

        "total_chunks":
        len(all_chunks),

        "total_vectors":
        total_vectors
    }


# -------------------------
# GENERATE QUESTIONS
# -------------------------

@app.post(
    "/generate-question-paper/"
)
async def generate_question_paper(
    request:
    QuestionRequest
):

    module_chunks = (
        load_chunks()
    )

    selected_chunks = (
        select_chunks(
            module_chunks,
            request.two_marks,
            request.seven_marks
        )
    )

    prompt = (
        create_prompt(
            selected_chunks,
            request.two_marks,
            request.seven_marks
        )
    )

    questions = (
        generate_questions(
            prompt,
            selected_chunks
        )
    )

    save_questions(
        questions
    )

    return {
        "message":
        "Question paper generated successfully 😤",

        "questions":
        questions
    }

@app.get(
    "/get-questions/"
)
async def get_questions():

    with open(
        "question_papers/generated_questions.json",
        "r",
        encoding="utf-8"
    ) as f:

        questions = json.load(f)

    return questions

# -------------------------
# GENERATE ANSWERS
# -------------------------

@app.post(
    "/generate-answers/"
)
async def generate_answers_api():

    answers = (
        generate_answers()
    )

    save_answers(
        answers
    )

    return {
        "message":
        "Answers generated successfully 😤",

        "answers":
        answers
    }


# -------------------------
# DOWNLOAD QUESTION PAPER
# -------------------------

@app.post(
    "/download-question-paper/"
)
async def download_question_paper(
    details:
    ExamDetails
):

    pdf_path = (
        create_question_paper(
            details
            .university_name,

            details
            .exam_code,

            details
            .exam_name,

            details
            .subject_name,

            details
            .exam_time
        )
    )

    return FileResponse(
        pdf_path,

        media_type=
        "application/pdf",

        filename=
        "question_paper.pdf"
    )


# -------------------------
# DOWNLOAD ANSWER PDF
# -------------------------

@app.get(
    "/download-answer-paper/"
)
async def download_answer_paper():

    pdf_path = (
        create_answer_pdf()
    )

    return FileResponse(
        pdf_path,

        media_type=
        "application/pdf",

        filename=
        "answer_paper.pdf"
    )

@app.post(
    "/save-student-answers/"
)
async def save_student_answers(
    data: dict
):

    os.makedirs(
        "student_answers",
        exist_ok=True
    )

    with open(
        "student_answers/student_answers.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )

    return {
        "message":
        "Student answers saved 😤"
    }

@app.get(
    "/download-student-answer-sheet/"
)
async def download_student_answer_sheet():

    pdf_path = (
        create_student_answer_pdf()
    )

    return FileResponse(
        pdf_path,

        media_type=
        "application/pdf",

        filename=
        "student_answer_sheet.pdf"
    )