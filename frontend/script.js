const BASE_URL = "http://127.0.0.1:8000";

let generatedQuestions = [];

let examTimer;
let timeLeft = 0;
let examSubmitted = false;


async function uploadPDFs() {

    const files =
        document.getElementById(
            "pdfFiles"
        ).files;

    if (files.length === 0) {

        alert("Select PDFs first 😭");
        return;
    }

    const formData =
        new FormData();

    for (let file of files) {

        formData.append(
            "files",
            file
        );
    }

    const response =
        await fetch(
            `${BASE_URL}/upload/`,
            {
                method: "POST",
                body: formData
            }
        );

    const data =
        await response.json();

    document.getElementById(
        "uploadStatus"
    ).innerHTML =
    data.message;
}


async function generateQuestions() {

    const twoMarks =
        parseInt(
            document.getElementById(
                "twoMarks"
            ).value
        );

    const sevenMarks =
        parseInt(
            document.getElementById(
                "sevenMarks"
            ).value
        );

    const response =
        await fetch(
            `${BASE_URL}/generate-question-paper/`,
            {
                method: "POST",

                headers: {
                    "Content-Type":
                    "application/json"
                },

                body: JSON.stringify({
                    two_marks: twoMarks,
                    seven_marks: sevenMarks
                })
            }
        );

    const data =
        await response.json();

    generatedQuestions =
        data.questions;

    const container =
        document.getElementById(
            "questions"
        );

    container.innerHTML = "";

    generatedQuestions.forEach(
        q => {

            container.innerHTML += `
            <div class="question-box">
                <h3>${q.question}</h3>
                <div class="question-meta">
                    ${q.module} | ${q.marks} Marks
                </div>
            </div>
            `;
        }
    );

    createStudentAnswerBoxes();

    examSubmitted = false;

    document
        .getElementById(
            "generateAnswersBtn"
        )
        .disabled =
        true;

    document
        .getElementById(
            "downloadStudentBtn"
        )
        .classList
        .add(
            "hidden"
        );

    document
        .getElementById(
            "downloadAnswerBtn"
        )
        .classList
        .add(
            "hidden"
        );

    document
        .getElementById(
            "saveAnswersBtn"
        )
        .disabled =
        false;

    startExamTimer();

    document
        .getElementById(
            "downloadQuestionBtn"
        )
        .classList
        .remove(
            "hidden"
        );
}

function showDownloadPopup() {

    document
        .getElementById(
            "popup"
        )
        .style.display =
        "flex";
}


function closePopup() {

    document
        .getElementById(
            "popup"
        )
        .style.display =
        "none";
}


async function downloadQuestionPaper() {

    const response =
        await fetch(
            `${BASE_URL}/download-question-paper/`,
            {
                method: "POST",

                headers: {
                    "Content-Type":
                    "application/json"
                },

                body: JSON.stringify({

                    university_name:
                    document.getElementById(
                        "universityName"
                    ).value,

                    exam_code:
                    document.getElementById(
                        "examCode"
                    ).value,

                    exam_name:
                    document.getElementById(
                        "examName"
                    ).value,

                    subject_name:
                    document.getElementById(
                        "subjectName"
                    ).value,

                    exam_time:
                    document.getElementById(
                        "examTime"
                    ).value
                })
            }
        );

    const blob =
        await response.blob();

    const url =
        window.URL.createObjectURL(
            blob
        );

    const a =
        document.createElement(
            "a"
        );

    a.href = url;

    a.download =
        "question_paper.pdf";

    a.click();

    closePopup();
}


/* ===========================
   TIMER FUNCTIONS
=========================== */

function startExamTimer() {

    const minutes =
        parseInt(
            document.getElementById(
                "examDuration"
            ).value
        );

    timeLeft =
        minutes * 60;

    updateTimer();

    clearInterval(
        examTimer
    );

    examTimer =
        setInterval(() => {

            timeLeft--;

            updateTimer();

            if (
                timeLeft <= 0
            ) {

                clearInterval(
                    examTimer
                );

                autoSubmitExam();
            }

        }, 1000);
}


function updateTimer() {

    const mins =
        Math.floor(
            timeLeft / 60
        );

    const secs =
        timeLeft % 60;

    document
        .getElementById(
            "timerDisplay"
        )
        .innerText =
        `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
}


async function autoSubmitExam() {

    if (
        examSubmitted
    ) {
        return;
    }

    await saveStudentAnswers(
        true
    );

    alert(
        "⛔ Time Over! Answers Submitted Automatically."
    );
}


/* ===========================
   ANSWER KEY
=========================== */

async function generateAnswers() {

    if (
        !examSubmitted
    ) {

        alert(
            "Save student answers first."
        );

        return;
    }

    const response =
        await fetch(
            `${BASE_URL}/generate-answers/`,
            {
                method: "POST"
            }
        );

    const data =
        await response.json();

    const container =
        document.getElementById(
            "answers"
        );

    container.innerHTML = "";

    data.answers.forEach(
        a => {

            container.innerHTML += `
            <div class="answer-box">
                <h3>${a.question}</h3>
                <p>${a.answer}</p>
            </div>
            `;
        }
    );

    document
        .getElementById(
            "downloadAnswerBtn"
        )
        .classList
        .remove(
            "hidden"
        );
}







function downloadAnswerKey() {

    if (
        !examSubmitted
    ) {

        alert(
            "Save answers first."
        );

        return;
    }

    window.open(
        `${BASE_URL}/download-answer-paper/`,
        "_blank"
    );
}


function createStudentAnswerBoxes() {

    const container =
        document.getElementById(
            "studentAnswerSection"
        );

    container.innerHTML = "";

    generatedQuestions.forEach(
        q => {

            container.innerHTML += `
            <div class="student-question">

                <h4>${q.question}</h4>

                <textarea
                    class="studentAnswer"
                    data-question="${q.question}"
                    data-marks="${q.marks}"
                ></textarea>

            </div>
            `;
        }
    );
}


async function saveStudentAnswers(
    auto = false
) {

    if (
        examSubmitted
    ) {

        alert(
            "Answers already submitted."
        );

        return;
    }

    const answers =
        document.querySelectorAll(
            ".studentAnswer"
        );

    const data = {

        student_name:
        document.getElementById(
            "studentName"
        ).value,

        roll_no:
        document.getElementById(
            "rollNo"
        ).value,

        two_mark_answers: [],

        seven_mark_answers: []
    };

    let twoCount = 1;

    let sevenCount = 11;

    let letter = "a";

    answers.forEach(
        box => {

            const marks =
                parseInt(
                    box.dataset.marks
                );

            if (
                marks === 2
            ) {

                data
                .two_mark_answers
                .push({

                    question_no:
                    String(
                        twoCount
                    ),

                    question:
                    box.dataset
                    .question,

                    answer:
                    box.value
                });

                twoCount++;
            }

            else {

                data
                .seven_mark_answers
                .push({

                    question_no:
                    `${sevenCount}${letter}`,

                    question:
                    box.dataset
                    .question,

                    answer:
                    box.value
                });

                if (
                    letter === "a"
                ) {

                    letter = "b";
                }

                else {

                    letter = "a";

                    sevenCount++;
                }
            }
        }
    );

    await fetch(
        `${BASE_URL}/save-student-answers/`,
        {
            method:
            "POST",

            headers: {
                "Content-Type":
                "application/json"
            },

            body:
            JSON.stringify(
                data
            )
        }
    );

    examSubmitted = true;

    clearInterval(
        examTimer
    );

    document
        .querySelectorAll(
            ".studentAnswer"
        )
        .forEach(
            box => {

                box.disabled =
                    true;
            }
        );

    document
        .getElementById(
            "saveAnswersBtn"
        )
        .disabled =
        true;

    document
        .getElementById(
            "generateAnswersBtn"
        )
        .disabled =
        false;

    document
        .getElementById(
            "downloadStudentBtn"
        )
        .classList
        .remove(
            "hidden"
        );

    if (!auto) {

        alert(
            "Answers Saved Successfully ✅"
        );
    }
}


function downloadStudentPDF() {

    if (
        !examSubmitted
    ) {

        alert(
            "Save answers first."
        );

        return;
    }

    window.open(
        `${BASE_URL}/download-student-answer-sheet/`,
        "_blank"
    );
}