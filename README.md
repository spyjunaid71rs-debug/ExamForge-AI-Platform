# Exam AI

## Overview

Exam AI is an AI-powered Question Paper, Examination, and Answer Generation System built using FastAPI, Groq LLM, FAISS Vector Database, Sentence Transformers, and ReportLab.

The system allows users to upload academic PDF modules, automatically generate question papers, conduct a timed examination, collect student answers, generate answer keys, and download all documents as PDFs.

Unlike traditional question generators, Exam AI provides a complete examination workflow from PDF upload to student answer submission and answer key generation.

---

## Features

### PDF Upload and Processing

* Upload multiple academic module PDFs.
* Extract text from PDFs automatically.
* Split content into meaningful chunks.
* Create and store vector embeddings for question generation.

### AI Question Generation

* Generate customizable:

  * 2 Mark Questions
  * 7 Mark Questions
* Questions are generated from uploaded modules.
* Questions are saved in JSON format.
* Module information is preserved for answer generation.

### Timed Examination System

* User specifies exam duration while generating questions.
* Countdown timer is displayed during the exam.
* Students answer questions directly in the system.
* Exam automatically submits when the timer reaches zero.
* Student answers can be submitted only once.
* Submitted answers become locked and cannot be edited.

### Controlled Examination Workflow

Before answer submission:

* Generate Answers button is disabled.
* Download Student Answer PDF is hidden.
* Download Answer Key PDF is unavailable.

After answer submission:

* Generate Answers becomes available.
* Student Answer PDF becomes available.
* Answer Key PDF becomes available.

This ensures that students complete the examination before accessing answer-related resources.

### Student Answer Management

Students can enter:

* Student Name
* Roll Number
* Answers

Features:

* Manual submission before timer ends.
* Automatic submission when time expires.
* One-time submission protection.
* Answer locking after submission.

### Question Paper Generation

* Generate university-style question papers.
* Download question papers as PDF.
* Supports:

  * University Name
  * Exam Code
  * Exam Name
  * Subject Name
  * Exam Duration

### AI Answer Generation

* Automatically generate answers for generated questions.
* Answers are saved in JSON format.
* Download answer keys as PDF.

### Student Answer Sheet PDF

* Generate student answer sheet PDF after submission.
* Includes:

  * Student Name
  * Roll Number
  * Submitted Answers

---

## Project Uniqueness

Most AI exam systems generate answers by searching the entire PDF collection every time a question is asked.

Exam AI follows a different approach:

1. During question generation, the system stores:

   * Module Name
   * Chunk ID
   * Question

2. During answer generation:

   * The corresponding chunk is identified.
   * Previous chunk, current chunk, and next chunk are retrieved.
   * Answers are generated using local contextual information.

Benefits:

* Faster answer generation
* Reduced search time
* Lower computation cost
* More context-focused answers
* Better scalability
* Consistent answer quality

---

## Technology Stack

### Backend

* FastAPI
* Python

### AI & NLP

* Groq LLM
* Sentence Transformers

### Vector Database

* FAISS

### PDF Processing

* PyPDF
* ReportLab

### Frontend

* HTML
* CSS
* JavaScript

---

## Project Workflow

PDF Upload

→ Text Extraction

→ Chunk Creation

→ FAISS Vector Storage

→ Question Generation

→ Exam Duration Selection

→ Timed Examination Starts

→ Student Answer Writing

→ Manual Submission OR Auto Submission on Time Expiry

→ Answer Locking

→ Student Answer PDF Generation

→ AI Answer Generation

→ Answer Key PDF Generation

---

## Future Enhancements

* Student answer evaluation
* Automatic marks allocation
* AI-based answer comparison
* Faculty dashboard
* Exam analytics
* Multi-subject support
* Automatic grading system
* Leaderboard and result generation

---

## Author

Junaid Hussain

B.Tech CSE (AIML)

Mohan Babu University
